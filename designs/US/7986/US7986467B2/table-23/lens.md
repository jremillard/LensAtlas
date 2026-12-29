# Zoom lens, 6 elements, 3.71 to 10.57 mm, f/2.86 to 5.61

- lens: US7986467B2/table-23
- source: US7986467B2
- example: Table 23, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 10.57
- f_number: 2.86 to 5.61
- half_field_deg: 32.45 to 11.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 3.71 to 10.57 mm at f/2.86 to 5.61, with a half field
of 32.45 to 11.75 degrees. The table gives 3 positions.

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
| 1 | 3.71 | 2.86 | 32.45 | 1.1 | 6.85 | 2.5 | 2.05 |
| 2 | 6.25 | 3.88 | 19.25 | 2.38 | 3.15 | 5.5 | 1.47 |
| 3 | 10.57 | 5.61 | 11.75 | 1.1 | 0.6 | 9.8 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -135.455 | 0.6 | 1.834 / 37.3 | element 1 |
| 2 | 7.251 | 1.21 | air |  |
| 3 | infinity | 5.5 | 1.834 / 37.3 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.82 | 1.3 | 1.583 / 30 | element 2, asphere |
| 6 | -10.811 | d6 | air | asphere |
| 7 | -8.952 | 0.5 | 1.53 / 55.8 | element 3, asphere |
| 8 | 17.473 | d8 | air |  |
| 9 | 3.182 | 1.51 | 1.583 / 59.5 | element 4, asphere, stop |
| 10 | -5.478 | 0.38 | air | asphere |
| 11 | 11.833 | 1.4 | 1.821 / 24.1 | element 5 |
| 12 | 2.424 | d12 | air | asphere |
| 13 | -7.537 | 1.2 | 1.53 / 55.8 | element 6 |
| 14 | -3.384 | d14 | air | asphere |
| 15 | infinity | 0.5 | 1.517 / 64.2 |  |
| 16 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.337E-04 | -1.094E-06 | 1.1716E-07 | 0 |
| 6 | 0 | -5.016E-04 | -1.391E-05 | 5.084E-06 | -3.015E-07 |
| 7 | 0 | 4.775E-04 | 5.5507E-06 | 8.7853E-07 | -3.371E-07 |
| 9 | 0 | -3.421E-03 | -1.053E-04 | -5.187E-05 | -6.734E-06 |
| 10 | 0 | 7.981E-03 | -8.935E-04 | 8.4E-06 | 0 |
| 12 | 0 | -4.742E-03 | 1.034E-03 | 8.935E-04 | -3.4E-04 |
| 14 | 0 | 6.353E-03 | 2.295E-04 | -5.449E-05 | 4.857E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 6.25 | mm | 0.025 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 10.57 | mm | 0.0423 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
