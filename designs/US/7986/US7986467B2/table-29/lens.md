# Zoom lens, 6 elements, 3.7 to 10.57 mm, f/2.86 to 5.68

- lens: US7986467B2/table-29
- source: US7986467B2
- example: Table 29, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 10.57
- f_number: 2.86 to 5.68
- half_field_deg: 32.45 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 9 aspheric surfaces. The focal length is 3.7 to 10.57 mm at f/2.86 to 5.68, with a half field of
32.45 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9. The patent says that the rim of this lens on the object side is the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.7 | 2.86 | 32.45 | 1.1 | 6.72 | 2.6 | 2.01 |
| 2 | 6.25 | 3.89 | 19.25 | 2.3 | 3.31 | 5.55 | 1.27 |
| 3 | 10.57 | 5.68 | 11.7 | 1.1 | 0.6 | 9.82 | 0.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.017 | 0.6 | 1.583 / 30 | element 1 |
| 2 | 5.949 | 1.32 | air | asphere |
| 3 | infinity | 5.5 | 1.607 / 27 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 8.876 | 1.37 | 1.607 / 27 | element 2, asphere |
| 6 | -18.969 | d6 | air | asphere |
| 7 | -15.671 | 0.5 | 1.53 / 55.8 | element 3, asphere |
| 8 | 8.08 | d8 | air |  |
| 9 | 3.089 | 1.55 | 1.583 / 59.5 | element 4, asphere, stop |
| 10 | -5.031 | 0.4 | air | asphere |
| 11 | 25.163 | 1.4 | 1.821 / 24.1 | element 5 |
| 12 | 2.595 | d12 | air | asphere |
| 13 | -5.362 | 1.43 | 1.53 / 55.8 | element 6, asphere |
| 14 | -2.736 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -7.045E-04 | -9.237E-06 | -1.73E-06 | 6.905E-08 |
| 5 | 0 | -1.192E-03 | 1.486E-05 | -1.052E-05 | 0 |
| 6 | 0 | -1.036E-03 | 5.4E-05 | -1.485E-05 | 4.273E-07 |
| 7 | 0 | 4.2E-04 | 7.773E-05 | -1.508E-05 | 9.323E-07 |
| 9 | 0 | -3.199E-03 | -1.34E-04 | -4.464E-05 | -1.287E-05 |
| 10 | 0 | 9.729E-03 | -1.112E-03 | 4.705E-06 | 0 |
| 12 | 0 | -4.979E-03 | 1.216E-03 | 1.622E-03 | -6.223E-04 |
| 13 | 0 | -6.854E-03 | 0 | 0 | 0 |
| 14 | 0 | 3.363E-03 | 1.632E-03 | -3.694E-04 | 4.36E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7 | mm | 0.051 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 6.25 | mm | 0.025 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 10.57 | mm | 0.0423 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
