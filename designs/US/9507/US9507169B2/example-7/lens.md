# Zoom lens, 13 elements, 72.14 to 203.68 mm, f/4.12

- lens: US9507169B2/example-7
- source: US9507169B2
- example: Example 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.14 to 203.68
- f_number: 4.12
- half_field_deg: 11 to 3.83
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens and imaging apparatus". It has 13
elements and 2 aspheric surfaces. The focal length is 72.14 to 203.68 mm at f/4.12, with a half
field of 11 to 3.83 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d18 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.14 | 4.12 | 11 | 1.5 | 22.067 | 12.61 | 15.515 | 18.126 |
| 2 | 120.11 | 4.12 | 6.48 | 58.779 | 19.437 | 6.344 | 21.781 | 13.406 |
| 3 | 203.68 | 4.12 | 3.83 | 76.541 | 1.5 | 2.495 | 25.63 | 18.706 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.51 | 3.402 | 1.7725 / 49.62 | element 1 |
| 2 | 471.503 | 0.2 | air |  |
| 3 | 138.72 | 1.5 | 1.6727 / 32.17 | element 2 |
| 4 | 62.298 | 6.028 | 1.497 / 81.61 | element 3 |
| 5 | 1557.77 | d5 | air |  |
| 6 | 717.948 | 1 | 1.9108 / 35.25 | element 4 |
| 7 | 18.413 | 4.239 | 1.9212 / 23.96 | element 5 |
| 8 | 82.689 | 1.72 | air |  |
| 9 | -64.356 | 1 | 1.834 / 37.35 | element 6 |
| 10 | 284.447 | d10 | air |  |
| 11 | 29.555 | 3.776 | 1.834 / 37.35 | element 7 |
| 12 | 281.869 | 1.743 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 32.617 | 4.383 | 1.5168 / 64.2 | element 8 |
| 15 | -52.916 | 1 | 1.9037 / 31.31 | element 9 |
| 16 | 25.397 | 2.156 | air |  |
| 17 | 26.659 | 4.98 | 1.4971 / 81.56 | element 10, asphere |
| 18 | -36.927 | d18 | air | asphere |
| 19 | 195.033 | 1 | 1.497 / 81.61 | element 11 |
| 20 | 29.174 | d20 | air |  |
| 21 | -81.984 | 2.732 | 1.8467 / 23.78 | element 12 |
| 22 | -38.884 | 14.268 | air |  |
| 23 | -26.41 | 1 | 1.4875 / 70.44 | element 13 |
| 24 | -964.49 | d24 | air |  |
| 25 | infinity | 2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -1.2265E-05 | -1.4384E-08 | -2.0345E-11 | 1.254E-13 |
| 18 | 0 | 7.1272E-06 | -2.6106E-08 | 7.0501E-11 | -2.2784E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.14 | mm | 0.289 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 120.11 | mm | 0.48 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 203.68 | mm | 0.815 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
