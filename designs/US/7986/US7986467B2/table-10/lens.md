# Zoom lens, 6 elements, 3.71 to 10.57 mm, f/2.86 to 5.47

- lens: US7986467B2/table-10
- source: US7986467B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 10.57
- f_number: 2.86 to 5.47
- half_field_deg: 32.45 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 3.71 to 10.57 mm at f/2.86 to 5.47, with a half field
of 32.45 to 12 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 3.71 | 2.86 | 32.45 | 1.1 | 7.17 | 2.93 |
| 2 | 6.25 | 3.69 | 19.25 | 2.97 | 3.26 | 4.98 |
| 3 | 10.57 | 5.47 | 12 | 1.25 | 0.6 | 9.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.844 | 0.6 | 2.082 / 30.1 | element 1 |
| 2 | 6.904 | 1.26 | air |  |
| 3 | infinity | 5.5 | 1.834 / 37.3 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 19.005 | 1.55 | 1.583 / 30 | element 2, asphere |
| 6 | -7.974 | d6 | air | asphere |
| 7 | -5.572 | 0.5 | 1.53 / 55.8 | element 3, asphere |
| 8 | 36.961 | d8 | air |  |
| 9 | 3.088 | 1.71 | 1.583 / 59.5 | element 4, asphere, stop |
| 10 | -4.841 | 0.4 | air | asphere |
| 11 | 13.115 | 1.4 | 1.821 / 24.1 | element 5 |
| 12 | 2.218 | d12 | air | asphere |
| 13 | -8.473 | 1.54 | 1.53 / 55.8 | element 6 |
| 14 | -3.322 | 1.14 | air | asphere |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.528E-04 | -6.44E-05 | 3.741E-06 | 0 |
| 6 | 0 | -3.431E-04 | -5.939E-05 | 6.659E-06 | -2.066E-07 |
| 7 | 0 | 8.612E-04 | 1.061E-05 | 4.841E-06 | -1.473E-06 |
| 9 | 0 | -3.892E-03 | -1.514E-04 | -3.825E-05 | -8.622E-06 |
| 10 | 0 | 9.612E-03 | -1.028E-03 | 2.013E-05 | 0 |
| 12 | 0 | -4.481E-03 | 2.814E-05 | 2.471E-03 | -8.527E-04 |
| 14 | 0 | 8.001E-03 | -7.89E-04 | 1.0624E-04 | -3.293E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 6.25 | mm | 0.025 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 10.57 | mm | 0.0423 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
