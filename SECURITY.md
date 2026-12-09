# Security Policy

## Supported Versions

The following versions of the project are currently being supported with security updates.

| Version | Supported          |
| ------- | ------------------ |
| 3.0.x   | :white_check_mark: |
| 2.0.x   | :white_check_mark: |
| < 1.0   | :x:                |

## Reporting a Vulnerability

We encourage responsible disclosure of security vulnerabilities. If you find something suspicious, we encourage and appreciate your report!

Ways to report
In order for the vulnerability reports to reach maintainers as soon as possible, the preferred way is to use the "report a vulnerability" button under the "security" tab of the associated GitHub Project.
This creates a private communication channel between the reporter and the maintainers.
Please include the requested information listed below (as much as you can provide) to help up better understand the nature and scope of the possible issue:

  * Type of issue if known (e.g. buffer overflow, SQL injection, cross-site scripting, etc.)
  * Full paths of source files(s) related to the manifestation of the issue
  * The location of the affected source code (tag/branch/commit or direct URL)
  * Any special configuration required to reproduce the issue
  * Step-by-step instructions to reproduce the issue
  * Proof-of-concept or exploit code (if possible)
  * Impact of the issue, including how an attacker might exploit the issue

This information will help us triage your report more quickly

# Rulesets
There are 2 rulesets active on this repo
 * Protect Main
 * Protect Dev

Protect Main protects the main branch and is much more secure than the dev branch that Protect Dev protects, this is because main is the production build of the code and is what is shipped out to our users
Both rulesets contain the following rules
 * Restrict deletions | this rule ensures that no one is able to delete any branches or tags within the repo so that nothing is accidentally deleted and lost.
 * Require pull requests | this ensures that pull requests are requires before code can be pushed to branches, this ensures that the code being pushed is up-to-date with the repo so that code is not overwritten or lost
 * Require code reviews from owners | this rule requires a review from the designated owner of the code before a pull request can be accepted, this is to ensure good code quality by having code reviewed
 * Block force pushes | this rule prevents the uses from using --force when making commits ensuring that any code or commit history is NOT overwritten
 * Require code scanning results | this rule makes it so that a report must be made by a code scanning tool before the pull request can be accepted, this repo uses CodeQL which creates a database and uses a set of queries to detect issues with the code for any errors or potential security warnings with of severity level of high or above, this is to ensure that ALL code pushed to the repo is functional and secure
 * Require code quality results | this rule makes it so that errors outright block pull requests from being accepted, this ensures that under no circumstances does broken code make it to the branch

The followings rules are exclusive to Protect Main
 * Require code quality results | On main this outright blocks all pull requests from being accepted if they have have errors or security warnings to ensure that our production does not have any security issues or broken code
