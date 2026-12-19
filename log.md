# Work log, 19 December 2026 (UTC)

- 17:08. Compared the PC-11761 statement, the synthetic single-feature scan and the proof in accepted issue #3152. The toy scan has a misspecified distance fit and is insufficient to set a physical bias bound. Kept only the analytic question. A free rescaling and a single biased fit are already known.
- Derived reachability for the intersection of two slope and amplitude bands. Simply averaging the two redshift curves can violate a slope bound near zero. Use the full interval of attainable derivatives and include the local calibration separately.
- 17:09. Ran sh verify.sh. Among 1,200 random rational polygonal pairs, 521 gave finite thresholds and 679 failed the derivative test. Forward interval propagation agreed. Changing the quadrature grid from 512 to 2,048 panels changed the displayed quantities by less than 7e-9.
- 17:12. Rechecked both anchored and unanchored constraints. For fixed expansion shape, monotonicity of the log-distance derivative controls the slope ratio. Distinguished sharp ideal risk from a lower bound after selection and measurement. The trace gives a verification excerpt.
