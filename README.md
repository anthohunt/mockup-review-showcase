**English** · [Français](README.fr.md)

# Mockup review room

**A client reviews the clickable mockup of their future app, and every remark becomes a numbered thread pinned to the screen element it is about.**

![A client comments on a button, validates a fix, switches to the phone view and opens the tracking list](docs/demo.gif)

*Screen recording of the real tool on a demo project with made-up data ("Biblio Quartier"). The interface is in French; captions are in English. [French captions](docs/demo.fr.gif).*

Project page: [ingevision.cloud](https://ingevision.cloud/en/?p=revue-maquettes) · The code, the mockups and their comments are private; this repository describes the project.

## Why

A mockup sent as a file gets lost in email: nobody knows which version the client saw, feedback arrives as a vague paragraph, and each project reinvents its own review page. The AI agents that build the mockups also need a way to publish without holding anyone's password.

## What the client can do

- **One link per project.** The client enters the project password, then a name and an email address. No account to create.
- **Comment on anything.** In comment mode, click an element, a section or a user story, or select a sentence. Each remark is either a change request or a question, with screenshots if needed.
- **Follow the status.** Each thread has a number and a status. A fixed thread waits for the client to validate it; clicking a thread opens its screen and highlights the element.
- **Compare versions.** One tab per version; older versions stay online with their own threads. A switch shows the mockup in a 390-pixel phone frame.
- **Accept or reject proposals.** Anything the AI adds without being asked is built switched off; the client tries it, then keeps it or not.
- **Say "comments done".** One button sends me an email when the client has finished.

## Architecture

![Architecture: the client opens the nginx hub, which checks the project password with the password service and serves the mockups and the shared template; threads go to the comment service, which emails the owner; the AI mockup agent publishes each version on the hub and tags it in a private git archive](docs/architecture.svg)

- **Hosting.** A single personal VPS, Docker behind Traefik: an nginx hub, a password service and a comment service (both in Python).
- **Access.** One password per project and one for the owner, stored as salted hashes. AI agents get a short-lived access token (15 minutes by default), valid for one project and never stored.
- **Shared template.** Every mockup loads the same versioned template. A read-only checker (Node.js, Playwright) opens the published mockup like a client would and fails it on any gap: wrong address, outdated template, undated version, missing tutorial, JavaScript error, horizontal scrolling on a 390-pixel screen.
- **Version history.** Each published version is tagged in a private git archive, so an older mockup can always be reopened.

## Status and limits

- **In use since 8 November 2026:** 10 projects and 43 archived versions as of 17 November 2026.
- **No public demo.** Every project sits behind its password; the recording above is the only public view.
- **One server.** No redundancy; the version archive in git is the backup.
- **Code not published.** This repository holds the description, the recordings and the diagram only. Its CI checks that the README links, images and EN/FR versions stay consistent.

## Author

Designed, built and run by **Anthony Hunt**, AI engineer in Albi, France: product design, template, services, deployment and the agent workflow.
[ingevision.cloud](https://ingevision.cloud/en/) (contact details on the site) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)

Text, recordings and diagram © Anthony Hunt, all rights reserved (see [LICENSE](LICENSE)).
