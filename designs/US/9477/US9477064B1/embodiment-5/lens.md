# Camera lens, 9 elements

- lens: US9477064B1/embodiment-5
- source: US9477064B1
- example: Embodiment 5, in text.md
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
elements and 2 aspheric surfaces. The patent prints no focal length; the table gives 3.073 mm.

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
| 1 | 28.484 | 1.5 | 1.491 / 59.9 | element 1 |
| 2 | 21.829 | 1.324 | air |  |
| 3 | 14.54 | 0.8 | 1.729 / 54.5 | element 2 |
| 4 | 3.484 | 3.412 | air |  |
| 5 | -7.956 | 0.75 | 1.517 / 64.2 | element 3 |
| 6 | 4.221 | 0.496 | air |  |
| 7 | 6.734 | 2.42 | 1.834 / 37.3 | element 4 |
| 8 | -6.734 | 0.135 | air |  |
| 9 | -5.596 | 3.881 | 1.517 / 64.2 | element 5 |
| 10 | -4.996 | 0.1 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.05 | 2.133 | 1.603 / 60.6 | element 6 |
| 13 | -3.424 | 0.5 | 1.699 / 30.2 | element 7 |
| 14 | 4.924 | 0.358 | air |  |
| 15 | 18.288 | 1.236 | 1.729 / 54.5 | element 8 |
| 16 | -38.49 | 1.321 | air |  |
| 17 | 8.467 | 3.717 | 1.514 / 56.8 | element 9, asphere |
| 18 | -9.596 | 1 | air | asphere |
| 19 | infinity | 0.3 | 1.517 / 64.2 |  |
| 20 | infinity | 1.218 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -0.97317 | -3.1359E-04 | -1.1772E-16 | 1.0499E-22 | -2.0882E-27 |
| 18 | 1.9906 | 1.2641E-04 | 6.4602E-18 | -5.5228E-24 | -8.8553E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.218 | mm | 0.061 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 3.073 mm follows from the table.
