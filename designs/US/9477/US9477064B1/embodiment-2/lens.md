# Camera lens, 9 elements

- lens: US9477064B1/embodiment-2
- source: US9477064B1
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 9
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

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing apparatus". It has 9
elements and 2 aspheric surfaces. The patent prints no focal length; the table gives 2.381 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.838 | 1.413 | 1.517 / 64.2 | element 1 |
| 2 | 7.266 | 3.335 | air |  |
| 3 | 13.49 | 0.754 | 1.729 / 54.5 | element 2 |
| 4 | 3.574 | 3.683 | air |  |
| 5 | -8.539 | 0.706 | 1.517 / 64.2 | element 3 |
| 6 | 4.975 | 0.376 | air |  |
| 7 | 7.076 | 2.451 | 1.834 / 37.3 | element 4 |
| 8 | -7.076 | 0.143 | air |  |
| 9 | -5.969 | 4.709 | 1.517 / 64.2 | element 5 |
| 10 | -5.404 | 0.387 | air |  |
| 11 | infinity | 0.094 | air | stop |
| 12 | 4.554 | 2.039 | 1.603 / 60.6 | element 6 |
| 13 | -3.375 | 0.471 | 1.699 / 30.2 | element 7 |
| 14 | 4.66 | 0.278 | air |  |
| 15 | 11.998 | 1.129 | 1.729 / 54.5 | element 8 |
| 16 | 670.707 | 1.923 | air |  |
| 17 | 7.053 | 2.864 | 1.514 / 56.8 | element 9, asphere |
| 18 | -8.936 | 1 | air | asphere |
| 19 | infinity | 0.3 | 1.517 / 64.2 |  |
| 20 | infinity | 1.057 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0.1655 | 2.8523E-04 | 3.1698E-06 | -5.1944E-22 | -4.3444E-27 |
| 18 | 2.4119 | 3.2268E-03 | 2.677E-17 | 5.3881E-24 | -3.9492E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.057 | mm | 0.048 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.381 mm follows from the table.
