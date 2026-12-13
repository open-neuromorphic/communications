# Governance Documentation and Decision Workflow

## 1. Purpose & Scope
Following the mandates of the 2026 Annual General Meeting (AGM) to adopt a flattened Core Leadership Team structure, Open Neuromorphic (ONM) requires a transparent, version-controlled, and auditable process for formalizing organizational decisions.

This policy defines the official workflow for proposing, debating, and ratifying policies, roles, and Charter amendments. The `open-neuromorphic/communications` GitHub repository serves as the official system of record for all ONM governance.

## 2. System of Record Structure
To maintain an organized and accessible history of operations, documentation must be filed in the appropriate directories within the `communications` repository:

*   **Organizational Charter:** The root-level `docs/ONM-Organisational-Charter.md` is the supreme governing document.
*   **Official Policies:** Operational rules, standards, and community guidelines are stored in `docs/policies/` (e.g., Sponsorship Policy, Code of Conduct, this document).
*   **Roles & Responsibilities:** Volunteer and Executive portfolios are documented in the `docs/initiatives/in-progress/` directory. Each initiative or operational portfolio must include a `README.md` defining the objectives and accountable parties, alongside any relevant operational playbooks.
*   **Operational Task Tracking:** The repository's **Issue Queue** is utilized for tracking day-to-day operations, task delegation, and public discussion of pending actions.

## 3. Decision Making & Voting via Pull Requests
To ensure that all strategic decisions are public, auditable, and collaborative, ONM utilizes GitHub Pull Requests (PRs) as our formal voting mechanism.

### 3.1. The PR Voting Process
When a new policy, role definition, or charter amendment is proposed, it must be submitted as a Pull Request.

*   **Scope & Focus:** To maintain clear discussions and accurate voting, each Pull Request must focus on a single, distinct proposal or conceptual change. Mixing unrelated policy updates or amendments into a single PR is strongly discouraged.
*   **The Submitter's Role:** The Core Leadership Team member who opens the Pull Request is implicitly recorded as voting "Approve" (in favor) of their proposal. The submitter owns the proposal and is responsible for facilitating the discussion, addressing concerns, and committing updates based on peer feedback.
*   **Discussion:** Debate and refinement of the proposal take place in the PR comments.
*   **Voting:** The formal casting of a vote by other Core Leadership Team members is executed via GitHub's "Pull Request Review" feature.
    *   **Approve:** Represents a "Yes" vote.
    *   **Request Changes:** Represents an objection or a request for revision.
*   **Auditability:** Once a PR meets the required approval threshold (defined below), merging the PR acts as the official ratification of the decision. The Git history serves as the public decision log.

### 3.2. Approval Thresholds
Different types of updates require different levels of consensus, reflecting the flat authority model. While a 2/3 majority is the operational baseline, **the ultimate goal is always full consensus (3/3 approval) among the Core Leadership Team**.

1.  **Minor Edits (Typos, Formatting, Broken Links):**
    *   Do not require formal review. Can be merged directly by any Core Leadership Team member to maintain repository hygiene.
2.  **Operational & Policy Adjustments (Non-Charter):**
    *   **Baseline & Full Participation Requirement:** A 2/3 majority of the Core Leadership Team is required to pass a proposal. However, a Pull Request **cannot be merged until 100% of the Core Leadership Team (3/3 input) has registered a response**. Since the PR submitter is assumed to be in favor, they must secure an "Approve" from a second member, *and* wait for the third member to provide input (Approve, Abstain, Veto, or Timeout) before merging.
    *   **Handling Objections & Abstentions:** In the spirit of consensus, if a Core Leadership Team member disagrees with a proposal or is unavailable, the following mechanisms fulfill their required input:
        *   **Explicit Abstention:** The member explicitly states they are withholding approval but not blocking the vote, allowing the 2/3 majority to enact the decision.
        *   **Implicit Abstention (Timeout):** If a Core Leadership Team member does not respond to a formal PR review request within two weeks (14 days), their inaction is automatically treated as an abstention so that operational velocity is not blocked. This timeout fulfills their required input.
        *   **Request Changes:** The member formally objects via a "Request Changes" review. This pauses the PR, prompting the submitter and approvers to work collaboratively on modifications to address the stated concerns. **Once the requested modifications are pushed to the PR, the 14-day timeout clock restarts.** If the objecting member does not re-review within that new 14-day window, it is treated as an implicit abstention.
        *   **Veto & Escalate:** If modifications fail to resolve the issue and a stalemate is reached, the holdout member may exercise a "veto." This blocks the PR from being merged by the Core Leadership Team's 2/3 majority and escalates the matter to the **voting members** (the advisory group of active voting members) for broader discussion and final resolution.
3.  **Strategic Consensus & Charter Amendments:**
    *   Requires a formal vote by the voting members as outlined in the Charter.
    *   *Execution:* The Core Leadership Team will finalize the exact wording via a PR. Once the Core Leadership Team aligns, the proposal is presented to the voting members (via email or General Meeting). Upon receiving a majority/quorum vote from the voting members, the PR is merged into the `main` branch, officially updating the Charter.

### 3.3. Member-Initiated Charter Amendments
In accordance with the ONM Organisational Charter, any community member has the right to propose an amendment.

*   **Submission Mechanism:** Members are encouraged to submit their proposed amendments by opening a Pull Request against the `docs/ONM-Organisational-Charter.md` file in the `communications` repository. (Alternatively, members may open a GitHub Issue outlining the exact text changes requested).
*   **Fulfilling the Notification Requirement:** The Charter states members must notify the Core Leadership Team at least one month prior to a General Meeting (GM). Submitting the PR/Issue and explicitly tagging the Core Leadership Team (or linking the PR in the `#fellows` or `#leadership` Discord channels) serves as official formal notification.
*   **Core Leadership Team Processing:** The Core Leadership Team will review the member's PR collaboratively to ensure the text is clear, properly formatted, and free of merge conflicts. The Core Leadership Team will not unilaterally reject a valid member proposal; rather, they will prepare it to be put before the voting members (either at the next GM or via an online ballot), provided the one-month notification requirement has been met.

## 4. Interaction with Discord Communications
While Discord is ONM's primary platform for real-time collaboration and community building, it is highly ephemeral.

*   **Informal Consensus:** Preliminary decision-making often occurs in Discord chats. Explicit confirmations or the use of the thumbs-up emoji (`👍`) by Core Leadership Team members constitutes an informal agreement.
*   **Formalization:** For any decision that alters policies, roles, or the Charter, this informal Discord consensus **must** be translated into a formal GitHub PR. The Discord chat link should be referenced in the PR description to provide historical context.

## 5. Process for Implementing the 2026 AGM Charter Mandates
During the 2026 AGM, the voting members approved the "spirit" of several motions (e.g., flattening the hierarchy, unpaid Core Leadership Team positions) while leaving the exact wording to be finalized by the incoming Core Leadership Team. Additionally, several proposals were tabled due to time constraints. To process these mandates, the Core Leadership Team will follow two distinct tracks:

### Track A: Formalizing AGM-Approved Motions
1.  **Drafting:** A Core Leadership Team member submits a Pull Request translating the approved AGM motions into concrete updates to the *ONM Organisational Charter*.
2.  **Core Leadership Team Alignment:** The Core Leadership Team members use the PR review process to finalize the exact wording, ensuring it aligns with the intent voted on at the AGM.
3.  **Final Ratification:** Once Core Leadership Team consensus is reached, the draft is circulated to the voting members to verify the wording matches the approved intent. Upon verification, the PR is merged.

### Track B: Championing Tabled Proposals
For proposals that were submitted to the AGM but not voted on:
1.  **Championing:** A Core Leadership Team member must voluntarily adopt the un-voted proposal to act as its "Champion."
2.  **Drafting:** The Champion submits the proposal as a Pull Request, drafting the necessary Charter amendments.
3.  **Core Leadership Team Alignment:** The Core Leadership Team reviews, refines, and aligns on the proposal via the PR process.
4.  **Voting Member Vote:** Because these proposals have not yet been approved by the community, the finalized PR text must be presented to the voting members for a formal vote. Upon receiving a majority/quorum vote, the PR is merged and the Charter is updated.