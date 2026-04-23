# {{Product}} — Research notes (pre-analysis)

Facts gathered from public pages + post-auth exploration. No interpretations yet.

> Fill this file before opening the audit HTML. See PLAYBOOK §2.

---

## Business model facts

From /about, /faq, /terms, /privacy, /pricing:

- **Legal entity / jurisdiction:** …
- **Delivery model:** …
- **Pricing model:** (one-off / subscription / freemium / commission) …
- **Fees / commission %:** …
- **Cancellation / refund policy:** …
- **Rescheduling policy:** …
- **Key booking/conversion flow as described publicly:**
  1. …
  2. …
- **Contact channels:** …

## App presence

- App Store: …
- Google Play: …
- Web: …
- Socials: …

## Roles and test accounts

| Role | Test account | Permissions tested |
|---|---|---|
| {{buyer/client}} | {{email or ID}} | … |
| {{seller/provider}} | {{email or ID}} | … |

## Flows I walked

- [ ] Unauth: landing → search → detail → (auth wall?)
- [ ] Unauth mobile: same
- [ ] Auth {{role A}}: login → core conversion flow → post-conversion
- [ ] Auth {{role B}}: login → provider onboarding → dashboard
- [ ] Empty / error states (zero-results, excluded filters, form errors)

## DOM-verified facts

List every claim that was confirmed by `browser_evaluate`:

- `{{selector}}` → `{{computed style or offsetParent result}}` → **finding #{{ID}}**
- …

## Implications for findings

**Still valid regardless of business model:**
- …

**Possibly wrong / needs downgrade after research:**
- …

**New findings surfaced:**
- …

## Open questions (for the client)

1. …
2. …
