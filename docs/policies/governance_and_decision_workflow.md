# Governance Documentation and Decision Workflow

## 1. Purpose & Scope
Following the mandates of the 2026 Annual General Meeting (AGM) to adopt a flattened **Core Leadership Team** structure (Governance Chair, Technical Chair, and Operations Chair), Open Neuromorphic (ONM) requires a transparent, version-controlled, and auditable process for formalizing organizational decisions without stalling operational momentum.

This policy defines the official workflow for proposing, debating, and ratifying operational actions, policies, roles, and Charter amendments, as well as official Voting Member communications. The `open-neuromorphic/communications` GitHub repository serves as the official system of record for all ONM governance.

*Terminology Note:* In alignment with the ratified Organisational Charter, this policy uses **Core Leadership Team** (replacing legacy "Executive Committee / EC") and **Voting Members** (replacing legacy "Fellows") to disambiguate governance members from Discord community members.

## 2. System of Record Structure
To maintain an organized and accessible history of operations, documentation must be filed in the appropriate directories within the `communications` repository:

*   **Organizational Charter:** `docs/ONM-Organisational-Charter.md` is the supreme governing document.
*   **Official Policies:** Operational rules, standards, and community guidelines are stored in `docs/policies/` (e.g., Sponsorship Policy, Definition of Open, this document).
*   **Roles & Responsibilities:** Volunteer and Core Leadership portfolios are documented in the `docs/initiatives/in-progress/` directory. Each initiative or operational portfolio should define its objectives, accountable parties, and relevant operational playbooks.
*   **Operational Task Tracking:** The repository's **Issue Queue** tracks day-to-day operations, infrastructure/Discord/repository requests, task delegation, and public discussion of pending actions.

## 3. Decision Making & Voting via Pull Requests and Issues
To ensure that organizational decisions are public, auditable, and collaborative, ONM uses GitHub Pull Requests (PRs) and structured Issues as its formal decision mechanism.

### 3.1. PR Facilitation, Discussion & Explicit Voting
When a new policy, role definition, or Charter amendment is proposed, it must be tracked via a Pull Request.

*   **Scope & Focus:** To maintain clear discussions and accurate voting, each Pull Request should focus on a single, distinct proposal or conceptual change. Mixing unrelated policy updates or amendments into a single PR is strongly discouraged.
*   **PR Facilitation (No Implicit Approval):** The **Operations Chair** facilitates formal governance and Charter-amendment PRs (and any officer may open internal operational or policy PRs). **Opening a PR is an administrative action, not an implicit vote of approval**, particularly when facilitating a Voting Member, community, or meeting-sourced proposal. The facilitating officer keeps formatting, discussion, and records clean.
*   **Discussion:** Debate and refinement take place in the PR or Issue comments.
*   **Explicit Voting:** All Core Leadership Team votes are recorded explicitly rather than assumed:
    *   Reviewing officers record votes via GitHub's **Pull Request Review** feature (**Approve** or **Request Changes**) or an explicit **Abstain** comment (and via explicit comments on operational Issues).
    *   Because GitHub does not allow a PR author to submit a "Review -> Approve" on their own PR, the officer who opened the PR records their position explicitly (`Approve`, `Abstain`, or `Administrative / Neutral`) in the PR description or a comment.
*   **Auditability:** Once a PR meets the required approval threshold (and Voting Member ratification where required), merging the PR acts as the official ratification of the decision. The Git history serves as the public decision log.

### 3.2. Approval Thresholds & Response Windows
Different categories of work carry different levels of risk and require proportional review windows. While **full consensus (3/3 approval)** among the Core Leadership Team is always the goal, silent inaction must not stall community momentum.

1.  **Minor Edits (Typos, Formatting, Broken Links):**
    *   Do not require formal review. Can be merged directly by any Core Leadership Team officer to maintain repository hygiene.

2.  **Internal Operational & Administrative Actions (72-Hour Lazy Consensus):**
    *   **Scope:** Day-to-day **internal, strictly ONM-owned** operational work handled collaboratively by the Core Leadership Team under the Charter, including internal website feature development, routine infrastructure updates, internal ONM repository requests, internal ONM Discord channel/role/bot requests, and standard administrative actions.
    *   **Exclusions:** Requests on behalf of third parties or external organizations (such as hosting a third-party repository under `open-neuromorphic`, provisioning Discord channels/bots for external projects, or entering external partnerships) are **excluded** from 72-hour lazy consensus and follow §3.2(3) below.
    *   **72-Hour Default Window:** Once a Core Leadership Team officer posts a clear internal operational proposal, PR, or action notice (explicitly noting their own approval) and tags the other officers, if **72 hours** elapse with no response or objection from the remaining officers, the proposal is treated as **approved by lazy consensus** and may proceed or merge.
    *   **Objections & Short Holds:** Any officer may pause the 72-hour clock with a `Request Changes` review or explicit hold comment (e.g., requesting time to review while traveling). Once revisions are pushed or concerns are addressed, a fresh 72-hour window begins. If disagreement persists, the item follows the `2/3` majority and Stewardship Hold process below.

3.  **Policies, Strategic Decisions & External / Third-Party Commitments (2/3 Majority + 7-Day Window):**
    *   **Scope:** Non-Charter policies (`docs/policies/`), organizational structure updates, third-party repository hosting or external Discord channel/bot requests, partnerships/MOUs, sponsorship frameworks, and long-term strategic initiatives (requiring majority approval under the Charter).
    *   **Approval & 7-Day Participation Window:** Requires a **`2/3` majority** of the Core Leadership Team (at least two of the three officers recording explicit `Approve` votes). Full participation (`3/3` input) is preferred, but to prevent indefinite stalls, the timeout for implicit abstention is **7 days (1 week)**:
        *   **Explicit Abstention:** The third officer explicitly states they are abstaining rather than blocking, allowing the `2/3` majority to enact the decision immediately.
        *   **Implicit Abstention (7-Day Timeout):** Once a PR has `2/3` explicit approval (with all officers tagged) and **7 days** pass with no response from the non-responding officer, their inaction is automatically treated as an implicit abstention so `2/3` approval can merge.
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
    *   *Execution:* The Operations Chair facilitates the exact draft PR in coordination with the other Chairs, circulates the finalized wording to active Voting Members (via email ballot or General Meeting), and merges the PR into `main` upon ratification. Approved amendments take effect the day after ratification.

### 3.3. Member-Initiated Charter Amendments & Exact-Text Standard
In accordance with the ONM Organisational Charter, any community member has the right to propose an amendment by notifying one of the three officers at least **one month prior to a General Meeting (GM)**.

*   **Accessible Submission Pathways:** The **Operations Chair**, working in tandem with the Governance and Technical Chairs, defines and publishes accessible amendment submission channels (such as a Google Form, email to `open.neuromorphic@gmail.com`, Discord / bot intake, or GitHub Issue/PR) so Voting Members do not need GitHub fluency to submit proposals.
*   **Neutral PR Facilitation:** Upon receiving a valid amendment submission, the Operations Chair opens a tracking Pull Request against `docs/ONM-Organisational-Charter.md` as **neutral administrative facilitation** (not an implicit endorsement) and works with the proposer and other officers to ensure clean formatting and merge readiness. Officers will not unilaterally reject a valid member proposal that meets the one-month notice rule.
*   **Exact-Text Voting Standard:** Proposed Charter amendments must have their **exact final wording** published in the PR and circulated to active Voting Members **before** the GM or online ballot. Amendments shall not be voted on "in spirit" for post-hoc drafting.

## 4. Interaction with Discord Communications
While Discord is ONM's primary platform for real-time collaboration and community building, it is ephemeral.

*   **Informal Consensus & Community Polls:** Preliminary coordination and community consultation polls often occur in Discord. Explicit confirmations or thumbs-up reactions by Core Leadership Team officers constitute informal agreement.
*   **Formalization:** For any decision that alters policies, roles, or the Charter, informal Discord consensus or poll outcomes **must** be translated into a formal GitHub PR referencing the Discord thread or community poll summary for historical context.

## 5. Official Voting Member Email Communications Schedule
Because active **Voting Members** may not monitor GitHub or Discord daily, the **Operations Chair** (in coordination with the Governance and Technical Chairs) is responsible for sending timely official email notices from ONM's primary account (`open.neuromorphic@gmail.com`). All official ballots and raw response exports must remain hosted under ONM's primary account so participation records stay auditable across Core Leadership transitions.

| Communication | Owner | Target Timing / Trigger | Required Contents & Charter Basis |
| :--- | :--- | :--- | :--- |
| **1. Annual GM & Election Announcement** | Operations Chair (with Core Leadership Team) | **At least 6 weeks before the GM** (giving >= 2 weeks ahead of the 1-month amendment cutoff) | GM date/time/format, Core Leadership Election timeline, accessible Charter amendment submission channels, and links to Voting Member & Officer nomination forms. |
| **2. Charter Amendment Cutoff & Exact-Text Circulation** | Operations Chair | **Cutoff:** `>= 1 month` before GM; **Circulation:** **at least 14 days before GM / ballot open** | Exact final wording (PR links) for every valid amendment, voting method (GM or online ballot), and Charter thresholds (`1/3` GM quorum or `>= 50%` online participation; `>= 2/3` majority). |
| **3. Prospective Voting Member Informal Email Vote** | Operations Chair | **Ahead of the GM** (or periodically as nominations arrive), with a **7-to-14 day** voting window | List of nominated / self-nominated candidates with brief expressions of interest for the Charter-mandated informal email vote among active Voting Members (simple majority determines invitations; presented at GM). |
| **4. Core Leadership Election Ballot & Candidate Statements** | Operations Chair | **At least 7-14 days before ballot closes** (or ahead of GM) | Official candidate slate, statements, ballot link hosted on `open.neuromorphic@gmail.com`, voting deadline, and quorum/majority rules. |
| **5. Post-Vote Ratification & Roll Update Notice** | Operations Chair | **Within 7 days after GM or ballot close** | Official tally summary, effective date of any ratified Charter amendments (day after ratification), incoming Core Leadership Team roster, and updated active Voting Member roll status. |
| **6. Probation / Standing Notice** *(direct private email)* | Operations Chair | **Annually ahead of GM** (mandatory in a probationary member's **final year of inactivity**) | Private notice to any Voting Member entering probation or nearing the 3-year inactive removal mark, stating how to retain active standing (attend a GM or submit a written Annual Report contribution). |
| **7. Formal Core Leadership Dispute Escalation Ballot** *(if triggered)* | Operations Chair (or escalating officers) | **Promptly upon `2/3` escalation**, completing the decisive vote **within 14 days** | Balanced summary of the unresolved dispute, links to the PR/discussion, official ballot link on `open.neuromorphic@gmail.com`, and voting deadline within the 14-day Charter window. |

## 6. Historical Record: 2026 AGM Charter Mandates (Completed October 2026)
*Historical Reference:* Following the February 2026 AGM, the Core Leadership Team used a two-track process (Track A for formalizing AGM-approved motions; Track B for championing tabled proposals) tracked in Issue `#130` and concluded via the October 2026 online ratification ballot. Future Charter amendments follow §3.2(5), §3.3, and §5 above.
