# Cyberphysical SQL Lab

A practice database for learning SQL through the lens of industrial asset monitoring — the same domain you'll work in for the eventual portfolio project.

---

## What's in the database

Three tables simulating a small UK industrial monitoring system:

**`assets`** (10 rows) — Battery management systems, motor controllers, and PLCs across three sites (Coventry, Solihull, Cambridge). Each has an install date and operational status.

**`sensor_readings`** (1,344 rows) — Voltage, temperature, current, and cycle-count readings taken every 2 hours over a week. Each tagged with a status (`normal`, `warning`, `critical`).

**`maintenance_events`** (15 rows) — Inspections, repairs, replacements, and decommissioning events with technician names and costs in GBP.

```
assets ──┐
         ├──< sensor_readings
         └──< maintenance_events
```

---

## How to use this lab

You're working through SQLBolt in parallel. After each cluster of SQLBolt lessons, come here and apply the concepts to this database. **Same syntax, different schema** — that's what makes the patterns generalise instead of getting memorised.

**Workflow per cluster:**

1. Complete the SQLBolt lessons listed
2. Open DBeaver → SQL Editor for this database
3. Attempt the exercises below **in order**
4. **Rule:** 20 minutes per exercise. If still stuck after 20, message me your attempt + the error/wrong output. The struggle is the learning — but stuck-spinning isn't, so know when to ask.
5. When you finish a cluster, write 2–3 sentences in your `notes/week-01-day-01.md`: what felt hard, what clicked, what you'd want to ask in an interview about this.

**No looking up solutions.** Don't search "find second-most-recent date SQL" — that defeats the entire point. If you genuinely can't crack one, ask me.

---

## Connecting in DBeaver

1. **Database** menu → **New Database Connection**
2. Select **SQLite** → Next
3. **Path/URL:** browse to `cyberphysical_assets.db`
4. **Test Connection** (it'll prompt to download the SQLite driver — accept)
5. **Finish**
6. Left sidebar → expand the connection → expand `Tables` → you'll see all three tables
7. Right-click the database → **SQL Editor** → **New SQL Editor**

You're ready.

---

## Exercises — Day 1

### After SQLBolt Lessons 1–3 (SELECT, WHERE)

1. Show every column of every asset.
2. Show only the `asset_name` and `location` for every asset.
3. Show every asset whose `asset_type` is `BMS`.
4. Show every asset based at `Coventry-Plant-1`.
5. Show every asset that is *not* `active` (use `!=` or `<>`).
6. Show every sensor reading where the `status` is `critical`. (Don't worry that there are many — we'll trim with LIMIT later.)

*Sanity check:* Q1 returns 10 rows. Q3 returns 4 rows. Q5 returns 2 rows.

### After SQLBolt Lessons 4–5 (More WHERE, ORDER BY, LIMIT)

7. Show every asset installed in 2024 or later. (Date comparison: `installed_date >= '2024-01-01'`.)
8. Show every BMS asset OR every asset at the `Cambridge-Lab` site. (One query, OR clause.)
9. Show all assets sorted by `installed_date`, oldest first. Then again, newest first.
10. Show only the 3 most recently installed assets.
11. Show all sensor readings for `asset_id = 1`, ordered by timestamp, but only the most recent 5.
12. Show all critical readings sorted by timestamp newest first.

*Sanity check:* Q9 (oldest first) starts with `PLC-Line-3` (2022). Q10 returns 3 rows. Q11 returns 5 rows.

### After SQLBolt Lesson 6 (Aggregates: COUNT, SUM, AVG, etc.)

13. How many assets are at each location? (Hint: `GROUP BY location`.)
14. How many sensor readings does each asset have? (Group by `asset_id`.)
15. What is the average voltage across all BMS-type sensor readings? (Filter `sensor_type = 'voltage'` first.)
16. What is the total maintenance cost (`SUM(cost_gbp)`) per asset?
17. For each `sensor_type`, show: the count of readings, the minimum value, the maximum value, and the average. One query, one result per sensor type.

*Sanity check:* Q13 shows three locations. Q15 should be roughly 3.85V. Q17 returns 4 rows (voltage, temperature, current, cycle_count).

### After SQLBolt Lessons 7–9 (JOINs: INNER, LEFT/OUTER)

18. For every maintenance event, show the `event_date`, `event_type`, and the `asset_name` of the asset it relates to. (INNER JOIN.)
19. For every asset, show its name and the event_date of its *most recent* maintenance event. (Tricky — needs MAX in a subquery or aggregation. If you get stuck, this is a good one to message me about — it's a real interview-tier question.)
20. Find every asset that has **never had** a maintenance event. (LEFT JOIN, look for NULLs.)
21. Show the total maintenance cost per location (across all assets at that location). (JOIN + GROUP BY.)
22. List every critical sensor reading along with the asset's name and location. (JOIN + WHERE.)

*Sanity check:* Q18 returns 15 rows. Q20 should return at least 1 asset.

---

## Day 1 Deliverable

By the end of the day:

- [ ] SQLBolt lessons 1–9 completed
- [ ] All 22 exercises above attempted (not necessarily all solved — partial progress is fine, that's why we have me)
- [ ] Your queries saved as `exercises-day-01.sql` in your notes (not in this lab folder — keep them in your `data-engineering-journey` repo)
- [ ] A `week-01-day-01.md` reflection with: 5 things learned, 2 things confusing, the hardest exercise rewritten in your own words

When you push to GitHub, send me the URL. I'll read your queries — not to grade them, but to flag the places where the syntax works but a hiring manager wouldn't accept it. Catching those habits early matters far more than perfection on Day 1.

---

## Important: don't commit the database file

Add this line to your `.gitignore` in your journey repo:

```
*.db
```

Data files don't belong in Git repos. Anyone cloning your work runs `python generate_db.py` to recreate the database. That's the convention.

---

## When you finish Day 1

Message me your repo URL. We'll do a five-minute review and lock in Day 2 (SQLBolt 10–13: NULLs, expressions, more aggregates — and the next batch of cyberphysical exercises). Day 3 we move from SQLite to PostgreSQL in Docker.

One day at a time. Don't read ahead.
