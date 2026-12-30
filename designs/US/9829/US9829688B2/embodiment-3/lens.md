# Zoom lens, 7 elements, 3.732 to 10.543 mm, f/3 to 6.15

- lens: US9829688B2/embodiment-3
- source: US9829688B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.732 to 10.543
- f_number: 3 to 6.15
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Zoom lens". It has 7 elements
and 7 aspheric surfaces. The patent prints no focal length; the table gives 3.733 mm. The focal
length is 3.732 to 10.543 mm at f/3 to 6.15. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | not given | 3 | not given | 0.6963 | 8.4422 | 1.6895 | 5.161 |
| 2 | not given | 4.28 | not given | 0.5579 | 4.6489 | 9.1949 | 1.592 |
| 3 | not given | 6.15 | not given | 0.5697 | 0.5719 | 1.5276 | 13.32 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.837 | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 5.719 | 1.037 | air |  |
| 3 | infinity | 4.2 | 1.8348 / 42.7 |  |
| 4 | infinity | 0.463 | air |  |
| 5 | -6.429 | 0.399 | 1.5253 / 55.95 | element 2, asphere |
| 6 | 7.89 | d6 | air |  |
| 7 | 5.694 | 0.883 | 1.7144 / 28.76 | element 3, asphere |
| 8 | 46.47 | d8 | air |  |
| 9 | infinity | 0.297 | air | stop |
| 10 | 9.572 | 3.491 | 1.4875 / 70.2 | element 4, asphere |
| 11 | -5.952 | 0.096 | air | asphere |
| 12 | 5.372 | 2.263 | 1.497 / 81.6 | element 5 |
| 13 | -8.893 | 0.088 | air |  |
| 14 | 47.477 | 0.436 | 1.9036 / 31.3 | element 6 |
| 15 | 3.767 | d15 | air | asphere |
| 16 | 16.637 | 1.505 | 1.5253 / 55.95 | element 7, asphere |
| 17 | 41.987 | d17 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 7.638483E-03 | -9.9045E-04 | 9.43935E-05 | -4.1904E-06 |
| 7 | 0 | -4.78221E-03 | 5.33846E-04 | -4.8449E-05 | 1.9457E-06 |
| 10 | 0 | -1.44115E-03 | -7.0045E-05 | 1.07311E-05 | -6.4522E-07 |
| 11 | 0 | 1.470065E-03 | -8.2365E-05 | 1.13419E-05 | -4.2666E-07 |
| 15 | 0 | -2.1883E-04 | 5.01641E-05 | 1.34483E-05 | 0 |
| 16 | 0 | 5.54136E-04 | -1.7094E-04 | 9.5469E-06 | 4.02515E-08 |
| 17 | 0 | 4.82469E-04 | -1.4512E-04 | 3.13911E-06 | 1.47088E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.161 | mm | 0.03 | printed | last thickness of the lens table in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.592 | mm | 0.03 | printed | last thickness of the lens table in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.32 | mm | 0.03 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.733 mm follows from the table.
- The positions were added in the second check: the printed image distance follows from the spaces
  at each of them. The focal lengths of table 10 (3.99, 6.7 and 11.26) are those of the second
  embodiment; this lens has 3.73, 6.28 and 10.54.
