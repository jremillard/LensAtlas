# Zoom lens, 6 elements

- lens: US9829688B2/embodiment-2
- source: US9829688B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Zoom lens". It has 6 elements
and 5 aspheric surfaces. The patent prints no focal length; the table gives 3.988 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.617 | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 6.969 | 0.651 | air |  |
| 3 | infinity | 4.2 | 1.8348 / 42.7 |  |
| 4 | infinity | 0.916 | air |  |
| 5 | -20.254 | 0.93 | 1.7144 / 28.76 | element 2, asphere |
| 6 | -7.945 | 11.348 | air |  |
| 7 | infinity | 0 | air |  |
| 8 | infinity | 0.751 | air |  |
| 9 | 5.704 | 3.491 | 1.4875 / 70.2 | element 3, asphere |
| 10 | -8.075 | 0.115 | air | asphere |
| 11 | 6.347 | 2.263 | 1.497 / 81.6 | element 4 |
| 12 | -22.216 | 0.436 | 1.9036 / 31.3 | element 5 |
| 13 | 4.195 | 0.903 | air |  |
| 14 | 17.26 | 1.596 | 1.5253 / 55.95 | element 6, asphere |
| 15 | -10.973 | 5.551 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 3.65693E-04 | -2.1566E-05 | 3.69722E-06 | -1.6974E-07 |
| 9 | 0 | -8.9129E-04 | -9.8902E-05 | 1.03991E-05 | -8.0881E-07 |
| 10 | 0 | 5.87821E-04 | -1.279E-04 | 1.59952E-05 | -1.1136E-06 |
| 14 | 0 | -1.3446E-04 | -1.1594E-04 | 3.0487E-06 | -7.4868E-07 |
| 15 | 0 | 7.98624E-05 | -5.1487E-05 | -7.3157E-06 | -5.7882E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 5.551 | mm | 0.08 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.988 mm follows from the table.
