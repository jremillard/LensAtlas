# Zoom lens, 12 elements, 12.37 to 98.97 mm, f/3.61 to 5.83

- lens: US9134517B2/example-12
- source: US9134517B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.37 to 98.97
- f_number: 3.61 to 5.83
- half_field_deg: 46.27 to 6.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 4 aspheric surfaces. The focal length is 12.37 to 98.97 mm at f/3.61
to 5.83, with a half field of 46.27 to 6.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 12.37 | 3.61 | 46.275 | 0.5 | 27.98 | 3.85 | 6.99 |
| 2 | 35.58 | 5.33 | 17.4 | 14.98 | 9.75 | 7.53 | 18.01 |
| 3 | 98.97 | 5.83 | 6.385 | 36.91 | 0.5 | 10.8 | 19.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.234 | 1.4 | 1.84666 / 23.78 | element 1 |
| 2 | 40 | 5.38 | 1.497 / 81.61 | element 2 |
| 3 | 142.112 | 0.15 | air |  |
| 4 | 42.739 | 3.61 | 1.816 / 46.62 | element 3 |
| 5 | 120 | d5 | air |  |
| 6 | 81.029 | 0.7 | 1.83481 / 42.71 | element 4 |
| 7 | 11.149 | 6.88 | air |  |
| 8 | -40.379 | 0.7 | 1.883 / 40.76 | element 5 |
| 9 | 41.92 | 0.4 | air |  |
| 10 | 25.071 | 3.64 | 1.84666 / 23.78 | element 6 |
| 11 | -77.219 | 2.03 | air |  |
| 12 | -31.741 | 0.7 | 1.497 / 81.61 | element 7 |
| 13 | -187.786 | d13 | air |  |
| 14 | 12.23 | 3.38 | 1.58313 / 59.38 | element 8, asphere |
| 15 | -28.618 | 1 | air | asphere |
| 16 | infinity | 1.5 | air | stop |
| 17 | 390.9 | 0.7 | 1.883 / 40.8 | element 9 |
| 18 | 9.9 | 3.9 | 1.497 / 81.61 | element 10 |
| 19 | -13.461 | d19 | air |  |
| 20 | -58.613 | 0.7 | 1.59551 / 39.24 | element 11 |
| 21 | 14 | d21 | air |  |
| 22 | -164.63 | 4 | 1.52542 / 55.78 | element 12, asphere |
| 23 | -21.689 | 12.74 | air | asphere |
| 24 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -1.026 | 1.82483E-05 | 4.12514E-07 | -4.4749E-10 |
| 15 | 0 | 1.19324E-04 | 6.23383E-08 | -1.85963E-09 |
| 22 | 0 | -4.12741E-05 | 1.17815E-07 | 0 |
| 23 | 0 | -4.15253E-05 | 5.36222E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.37 | mm | 0.0495 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.275 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 35.58 | mm | 0.142 | printed | TABLE-US-00012 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.4 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 98.97 | mm | 0.396 | printed | TABLE-US-00012 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.385 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
