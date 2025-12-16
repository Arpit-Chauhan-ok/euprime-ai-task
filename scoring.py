def score_lead(lead):
    score = 0

    # Role Fit
    title = lead['title'].lower()
    if any(k in title for k in ['toxicology', 'safety', 'hepatic', '3d']):
        score += 30

    # Scientific Intent
    if lead['recent_liver_paper']:
        score += 40

    # Company Intent
    if lead['funding_stage'] in ['Series A', 'Series B']:
        score += 20

    # Technographic
    if lead['uses_invitro']:
        score += 15
    if lead['open_to_nams']:
        score += 10

    # Location Hub
    if lead['hq'] in ['Boston', 'Cambridge', 'Bay Area', 'Basel', 'UK Golden Triangle']:
        score += 10

    return min(score, 100)
