# Governance Documentation and Decision Workflow

## 1. Purpose & Scope
Following the mandates of the 2026 Annual General Meeting (AGM) to adopt a flattened **Core Leadership Team** structure (Governance Chair, Technical Chair, and Operations Chair), Open Neuromorphic (ONM) requires a transparent, version-controlled, and auditable process for formalizing organizational decisions without stalling operational momentum.

This policy defines the official workflow for proposing, debating, and ratifying operational actions, policies, roles, and Charter amendments. The `open-neuromorphic/communications` GitHub repository serves as the official system of record for all ONM governance.

*Terminology Note:* In alignment with the ratified Organisational Charter, this policy uses **Core Leadership Team** (replacing legacy "Executive Committee / EC") and **Voting Members** (replacing legacy "Fellows") to disambiguate governance members from Discord community members.

## 2. System of Record Structure
To maintain an organized and accessible history of operations, documentation must be filed in the appropriate directories within the `communications` repository:

*   **Organizational Charter:** `docs/ONM-Organisational-Charter.md` is the supreme governing document.
*   **Official Policies:** Operational rules, standards, and community guidelines are stored in `docs/policies/` (e.g., Sponsorship Policy, Definition of Open, this document).
*   **Roles & Responsibilities:** Volunteer and Core Leadership portfolios are documented in the `docs/initiatives/in-progress/` directory. Each initiative or operational portfolio should define its objectives, accountable parties, and relevant operational playbooks.
*   **Operational Task Tracking:** The repository's **Issue Queue** tracks day-to-day operations, infrastructure/Discord/repository requests, task delegation, and public discussion of pending actions.

## 3. Decision Making & Voting via Pull Requests and Issues
To ensure that organizational decisions are public, auditable, and collaborative, ONM uses GitHub Pull Requests (PRs) and structured Issues as its formal decision mechanism.

### 3.1. The PR Review & Voting Process
When a new policy, role definition, or Charter amendment is proposed, it must be submitted as a Pull Request.

*   **Scope & Focus:** To maintain clear discussions and accurate voting, each Pull Request should focus on a single, distinct proposal or conceptual change. Mixing unrelated policy updates or amendments into a single PR is strongly discouraged.
*   **The Submitter's Role:** The Core Leadership Team officer who opens the Pull Request is implicitly recorded as voting "Approve" (in favor) of their proposal. The submitter owns the proposal and is responsible for facilitating discussion, addressing concerns, and committing updates based on peer feedback.
*   **Discussion:** Debate and refinement take place in the PR or Issue comments.
*   **Voting:** Formal votes by other Core Leadership Team officers are recorded via GitHub's "Pull Request Review" feature (or explicit comments on operational Issues):
    *   **Approve:** Represents a "Yes" vote.
    *   **Request Changes:** Represents an objection or request for revision.
*   **Auditability:** Once a PR meets the required approval threshold (defined below), merging the PR acts as the official ratification of the decision. The Git history serves as the public decision log.

### 3.2. Approval Thresholds & Response Windows
Different categories of work carry different levels of risk and require proportional review windows. While **full consensus (3/3 approval)** among the Core Leadership Team is always the goal, silent inaction must not stall community momentum.

1.  **Minor Edits (Typos, Formatting, Broken Links):**
    *   Do not require formal review. Can be merged directly by any Core Leadership Team officer to maintain repository hygiene.

2.  **Internal Operational & Administrative Actions (72-Hour Lazy Consensus):**
    *   **Scope:** Day-to-day **internal, strictly ONM-owned** operational work handled collaboratively by the Core Leadership Team under the Charter, including internal website feature development, routine infrastructure updates, internal ONM repository requests, internal ONM Discord channel/role/bot requests, and standard administrative actions.
    *   **Exclusions:** Requests on behalf of third parties or external organizations (such as hosting a third-party repository under `open-neuromorphic`, provisioning Discord channels/bots for external projects, or entering external partnerships) are **excluded** from 72-hour lazy consensus and follow §3.2(3) below.
    *   **72-Hour Default Window:** Once a Core Leadership Team officer posts a clear proposal, PR, or action notice and tags the other officers, if **72 hours** elapse with no response or objection from the remaining officers, the proposal is treated as **approved by lazy consensus** and may proceed or merge.
    *   **Objections & Short Holds:** Any officer may pause the 72-hour clock with a `Request Changes` review or explicit hold comment (e.g., requesting time to review while traveling). Once revisions are pushed or concerns are addressed, a fresh 72-hour window begins. If disagreement persists, the item follows the `2/3` majority and Stewardship Hold process below.

3.  **Policies, Strategic Decisions & External / Third-Party Commitments (2/3 Majority + 7-Day Window):**
    *   **Scope:** Non-Charter policies (`docs/policies/`), organizational structure updates, third-party repository hosting or external Discord channel/bot requests, partnerships/MOUs, sponsorship frameworks, and long-term strategic initiatives (requiring majority approval under the Charter).
    *   **Approval & 7-Day Participation Window:** Requires a **`2/3` majority** of the Core Leadership Team (submitter + at least one approving officer). Full participation (`3/3` input) is preferred, but to prevent indefinite stalls, the timeout for implicit abstention is **7 days (1 week)**:
        *   **Explicit Abstention:** The third officer explicitly states they are abstaining rather than blocking, allowing the `2/3` majority to enact the decision immediately.
        *   **Implicit Abstention (7-Day Timeout):** Once a PR has `2/3` approval (or has been open for review with explicit officer tags) and **7 days** pass with no response from the non-responding officer, their inaction is automatically treated as an implicit abstention so `2/3` approval can merge.
        *   **Request Changes:** Any officer may formally object via a `Request Changes` review, pausing the PR so the team can collaborate on revisions. Once requested modifications are pushed, a fresh **7-day** review window begins; if the objecting officer does not re-review within 7 days, it is treated as an implicit abstention.
    *   **Stewardship Hold -> Community Consultation (1/3 Officer Escalation to Community):**
        *   As community stewards, if a single Core Leadership Team officer (`1/3`) maintains a substantive objection after good-faith revisions fail to resolve it (for example, if they believe a proposal falls short of ONM's Charter purpose or community interest), they may invoke a **Stewardship Hold for Community Consultation**.
        *   Under a Stewardship Hold, the Core Leadership Team pauses the merge and hosts a time-boxed **5-to-7 day community poll and feedback thread** (e.g., on Discord) fairly presenting both perspectives.
        *   After the consultation window closes, the Core Leadership Team reviews and explicitly considers the community input in the PR comments and holds a final vote. A **`2/3` majority** decides the policy or operational PR (with any dissenting officer's rationale documented publicly on the PR).

4.  **Formal Binding Dispute Escalation (Charter Mandate - 2/3 to Voting Members):**
    *   In accordance with the ratified Organisational Charter (*Elections and Terms*), if an unresolved dispute within the Core Leadership Team reaches a stalemate that officers wish to refer for a **binding governance decision**, it shall be escalated to the active **Voting Members** for a decisive vote within **14 days**, provided **at least two of the three officers (`2/3`)** vote to initiate the escalation.
    *   This formal Charter mechanism is distinct from the `1/3` Stewardship Hold (community consultation) above: a lone officer can always bring a contested decision to the broader community for input, while a binding Voting Member escalation requires `2/3` of the Core Leadership Team per the Charter.

5.  **Charter Amendments:**
    *   Requires a formal vote by active **Voting Members** as defined in the Organisational Charter (`>= 2/3` majority at a quorate General Meeting or via online ballot with `>= 50%` participation).
    *   *Execution:* The Core Leadership Team aligns on exact draft wording via a PR, circulates the proposal to active Voting Members (via email ballot or General Meeting), and merges the PR into `main` upon ratification. Approved amendments take effect the day after ratification.

### 3.3. Member-Initiated Charter Amendments
In accordance with the ONM Organisational Charter, any community member has the right to propose an amendment.

*   **Submission Mechanism:** Members are encouraged to submit proposed amendments by opening a Pull Request against `docs/ONM-Organisational-Charter.md` in the `communications` repository (or opening a GitHub Issue outlining the exact text changes requested).
*   **Fulfilling the Notification Requirement:** The Charter states members must notify an officer at least one month prior to a General Meeting (GM). Submitting the PR/Issue and tagging the Core Leadership Team (or linking it in the relevant governance Discord channels) serves as formal notification.
*   **Core Leadership Team Processing:** The Core Leadership Team will review the PR collaboratively to ensure clear text, clean formatting, and no merge conflicts. Officers will not unilaterally reject a valid member proposal; rather, they will prepare it to be put before active Voting Members (at the next GM or via online ballot), provided the one-month notification requirement has been met.

## 4. Interaction with Discord Communications
While Discord is ONM's primary platform for real-time collaboration and community building, it is ephemeral.

*   **Informal Consensus:** Preliminary coordination and community polls often occur in Discord. Explicit confirmations or thumbs-up reactions by Core Leadership Team officers constitute informal agreement.
*   **Formalization:** For any decision that alters policies, roles, or the Charter, informal Discord consensus **must** be translated into a formal GitHub PR referencing the Discord thread or community poll summary for historical context.

## 5. Historical Record: 2026 AGM Charter Mandates (Completed October 2026)
*Historical Reference:* Following the February 2026 AGM, the Core Leadership Team used a two-track process (Track A for formalizing AGM-approved motions; Track B for championing tabled proposals) tracked in Issue `#130` and concluded via the October 2026 online ratification ballot. Future Charter amendments follow §3.2(5) and §3.3 above.
