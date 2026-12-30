# Zoom lens, 6 elements, 3.99 to 11.26 mm, f/3 to 6.15

- lens: US9829688B2/embodiment-2
- source: US9829688B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.99 to 11.26
- f_number: 3 to 6.15
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Zoom lens". It has 6 elements
and 5 aspheric surfaces. The patent prints no focal length; the table gives 3.988 mm. The focal
length is 3.99 to 11.26 mm at f/3 to 6.15. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.99 | 3 | not given | 0.9162 | 11.3476 | 0.9026 | 5.551 |
| 2 | 6.7 | 4.28 | not given | 1.4108 | 5.8048 | 7.9812 | 3.523 |
| 3 | 11.26 | 6.15 | not given | 1.6509 | 0.9839 | 14.4037 | 1.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.617 | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 6.969 | 0.651 | air |  |
| 3 | infinity | 4.2 | 1.8348 / 42.7 |  |
| 4 | infinity | d4 | air |  |
| 5 | -20.254 | 0.93 | 1.7144 / 28.76 | element 2, asphere |
| 6 | -7.945 | d6 | air |  |
| 7 | infinity | 0 | air |  |
| 8 | infinity | 0.751 | air |  |
| 9 | 5.704 | 3.491 | 1.4875 / 70.2 | element 3, asphere |
| 10 | -8.075 | 0.115 | air | asphere |
| 11 | 6.347 | 2.263 | 1.497 / 81.6 | element 4 |
| 12 | -22.216 | 0.436 | 1.9036 / 31.3 | element 5 |
| 13 | 4.195 | d13 | air |  |
| 14 | 17.26 | 1.596 | 1.5253 / 55.95 | element 6, asphere |
| 15 | -10.973 | d15 | air | asphere, to the image |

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
| f_1 | focal length | position 1 | 3.99 | mm | 0.016 | printed | last thickness of the lens table in text.md |
| f_2 | focal length | position 2 | 6.7 | mm | 0.0268 | printed | last thickness of the lens table in text.md |
| f_3 | focal length | position 3 | 11.26 | mm | 0.045 | printed | last thickness of the lens table in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.551 | mm | 0.03 | printed | last thickness of the lens table in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.523 | mm | 0.03 | printed | last thickness of the lens table in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.69 | mm | 0.036 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.988 mm follows from the table.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
