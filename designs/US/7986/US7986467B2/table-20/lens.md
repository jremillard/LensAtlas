# Zoom lens, 6 elements, 3.71 to 10.57 mm, f/2.87 to 5.54

- lens: US7986467B2/table-20
- source: US7986467B2
- example: Table 20, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 10.57
- f_number: 2.87 to 5.54
- half_field_deg: 32.45 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 3.71 to 10.57 mm at f/2.87 to 5.54, with a half field
of 32.45 to 11.7 degrees. The table gives 3 positions.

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
| 1 | 3.71 | 2.87 | 32.45 | 1.1 | 6.77 | 2.8 | 2 |
| 2 | 6.25 | 3.86 | 19.25 | 2.46 | 3.07 | 5.7 | 1.44 |
| 3 | 10.57 | 5.54 | 11.7 | 1.1 | 0.5 | 9.97 | 1.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.437 | 0.6 | 1.834 / 37.3 | element 1 |
| 2 | 6.349 | 1.31 | air |  |
| 3 | infinity | 5.5 | 1.834 / 37.3 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 14.351 | 1.3 | 1.583 / 30 | element 2, asphere |
| 6 | -12.075 | d6 | air | asphere |
| 7 | -9.513 | 0.5 | 1.53 / 55.8 | element 3, asphere |
| 8 | 13.751 | d8 | air |  |
| 9 | 3.257 | 1.51 | 1.583 / 59.5 | element 4, asphere, stop |
| 10 | -5.515 | 0.35 | air | asphere |
| 11 | 12.239 | 1.4 | 1.821 / 24.1 | element 5 |
| 12 | 2.636 | d12 | air | asphere |
| 13 | -5.854 | 1.16 | 1.53 / 55.8 | element 6 |
| 14 | -3.167 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.811E-04 | 2.006E-05 | -8.461E-06 | 2.223E-07 |
| 6 | 0 | -6.149E-04 | 2.431E-05 | -8.55E-06 | 3.566E-07 |
| 7 | 0 | 4.607E-04 | 2.282E-05 | -6.149E-06 | 4.258E-07 |
| 9 | 0 | -3.08E-03 | -1.066E-04 | -5.394E-05 | -6.422E-06 |
| 10 | 0 | 7.688E-03 | -9.015E-04 | 6.406E-06 | 0 |
| 12 | 0 | -3.686E-03 | 1.314E-03 | 6.78E-04 | -2.684E-04 |
| 14 | 0 | 7.702E-03 | -1.335E-05 | -3.161E-06 | 2.825E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 6.25 | mm | 0.025 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 10.57 | mm | 0.0423 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
