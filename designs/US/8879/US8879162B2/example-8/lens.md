# Zoom lens, 6 elements, 4.98 to 19.11 mm, f/2.97 to 6.7

- lens: US8879162B2/example-8
- source: US8879162B2
- example: Example 8, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.98 to 19.11
- f_number: 2.97 to 6.7
- half_field_deg: 42.37 to 11.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 7 aspheric surfaces. The focal length is 4.98 to 19.11 mm at
f/2.97 to 6.7, with a half field of 42.37 to 11.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.98 | 2.97 | 42.365 | 10.84 | 2.37 | 3.9 |
| 2 | 9.5 | 4.18 | 22.14 | 4.41 | 7.69 | 3.55 |
| 3 | 19.11 | 6.7 | 11.335 | 0.72 | 17.94 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.629 | 0.91 | 1.43875 / 94.93 | element 1, asphere |
| 2 | 6.447 | 1.6 | air | asphere |
| 3 | 11.163 | 1.16 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 14 | d4 | air | asphere |
| 5 | infinity | 0.74 | air | stop |
| 6 | 4.261 | 1.34 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -13.881 | 0.1 | air | asphere |
| 8 | 6.367 | 1.2 | 1.58313 / 59.38 | element 4 |
| 9 | -43.376 | 0.4 | 1.64769 / 33.79 | element 5 |
| 10 | 2.895 | d10 | air |  |
| 11 | -43.005 | 1.57 | 1.53071 / 55.69 | element 6 |
| 12 | -7.771 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.1984E-03 | -8.43252E-05 | 1.56476E-06 | -1.20001E-08 |
| 2 | 0.405 | 2.25368E-03 | 5.48189E-05 | -4.31752E-06 | 0 |
| 3 | 0 | -4.43614E-04 | 0 | 0 | 0 |
| 4 | 0 | -9.95014E-04 | -2.7605E-05 | 1.4764E-06 | -2.0923E-08 |
| 6 | 0.37 | -2.52997E-03 | 8.77165E-05 | -5.70302E-05 | 0 |
| 7 | 0 | 1.29034E-04 | 1.38889E-04 | -5.35032E-05 | 0 |
| 12 | 0 | 6.34942E-04 | -1.39741E-05 | 4.07374E-07 | -4.92068E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.98 | mm | 0.0199 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 19.11 | mm | 0.0764 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
