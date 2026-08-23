# Ranked area loading — M = Q / (A_wetted × ΔT_allow)

Ranked most aggressive first. Each product is judged against its own
still-air ceiling (convection + envelope radiation for its own geometry);
entries marked `*` demand more than their own ceiling supplies.

| # | Product | Module / config | Q (W) | ΔT (K) | A_wetted (m²) | M (W/m²K) | Own ceiling | W/L |
|---|---|---|---|---|---|---|---|---|
| 1 | Syslogic RPC RML A4AGX | Jetson AGX Orin 64GB | 60 | 15 | 0.27 | 14.8 * | ~9.7 | 14.1 |
| 2 | Advantech UNO-2484G | Core i7-U 15 W | 30 | 25 | 0.1 | 12.0 | ~13.4 | 26.8 |
| 3 | OnLogic Karbon 801 | 12th-gen Core, 35 W fanless | 45 | 15 | 0.28 | 10.7 | ~10.7 | 14.1 |
| 4 | Cincoze DS-1300 | Xeon/Core, 35 W config | 45 | 15 | 0.33 | 9.1 | ~9.8 | 8.6 |
| 5 | Moxa V2406C | Core i7-U 15 W | 25 | 15 | 0.19 | 8.8 | ~10.7 | 8.9 |
| 6 | OnLogic Karbon 804 | 12th-gen Core, 35 W fanless | 50 | 15 | 0.4 | 8.3 | ~9.7 | 5.5 |
| 7 | Neousys NRU-220S | AGX Orin, 30 W passive mode | 40 | 15 | 0.35 | 7.6 | ~8.4 | 15.2 |
| 8 | Vecow EAC-5000 | AGX Orin, 30 W fanless | 40 | 15 | 0.35 | 7.6 | ~9.4 | 6.4 |
| 9 | Neousys SEMIL-1700 | Xeon E, IP67 | 50 | 15 | 0.45 | 7.4 | ~9.0 | 8.1 |
| 10 | Crewline trial box | AGX Orin, 100 W internal | 100 | 30 | 1.16 | 2.9 | ~7.7 | 7.2 |

**Notes**

- **Syslogic RPC RML A4AGX** — 7.4 at 30 W sustained; A_wetted EST
- **Advantech UNO-2484G** — A_wetted EST
- **OnLogic Karbon 801** — Q EST; A_wetted EST
- **Cincoze DS-1300** — Q EST; A_wetted EST
- **Moxa V2406C** — Q EST; A_wetted EST
- **OnLogic Karbon 804** — Q EST; A_wetted EST
- **Neousys NRU-220S** — Q EST; A_wetted EST
- **Vecow EAC-5000** — Q EST; A_wetted EST
- **Neousys SEMIL-1700** — Q EST; A_wetted EST
- **Crewline trial box** — 4.4 fin-deck-only (0.762 m2 published); 1.16 incl. EST walls; deep-channel convection ~5.4 supply per its own ledger (flat-plate term overstates it)
