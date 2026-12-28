# Zoom lens, 6 elements, 4.99 to 19.16 mm, f/2.95 to 6.68

- lens: US8879162B2/example-6
- source: US8879162B2
- example: Example 6, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.99 to 19.16
- f_number: 2.95 to 6.68
- half_field_deg: 42.17 to 11.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 7 aspheric surfaces. The focal length is 4.99 to 19.16 mm at
f/2.95 to 6.68, with a half field of 42.17 to 11.15 degrees. The table gives 3 positions.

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
| 1 | 4.99 | 2.95 | 42.175 | 10.63 | 2.37 | 3.91 |
| 2 | 9.52 | 4.19 | 21.96 | 4.33 | 8.09 | 3.35 |
| 3 | 19.16 | 6.68 | 11.15 | 0.51 | 18.46 | 3.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.034 | 0.1 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 4.86 | 1.5 | air | asphere |
| 3 | 7.865 | 1.6 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 14 | d4 | air | asphere |
| 5 | infinity | 0.74 | air | stop |
| 6 | 4.429 | 1.48 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -11.55 | 0.1 | air | asphere |
| 8 | 7.628 | 1.2 | 1.58313 / 59.38 | element 4 |
| 9 | -17.498 | 0.4 | 1.64769 / 33.79 | element 5 |
| 10 | 3.174 | d10 | air |  |
| 11 | -94.557 | 1.79 | 1.53071 / 55.69 | element 6 |
| 12 | -8.432 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.30625E-03 | -6.92556E-05 | 1.71259E-06 | -1.77917E-08 |
| 2 | -0.572 | 1.11928E-03 | 3.06525E-05 | -2.036E-06 | 0 |
| 3 | 0 | -8.4969E-04 | 0 | 0 | 0 |
| 4 | 0 | -9.95014E-04 | -2.7605E-05 | 1.4764E-06 | -2.0923E-08 |
| 6 | 0.37 | -2.29302E-03 | -1.20091E-05 | -2.23007E-05 | 0 |
| 7 | 0 | 4.162E-04 | 4.10538E-05 | -1.97552E-05 | 0 |
| 12 | 0 | 6.34942E-04 | -1.39741E-05 | 4.07374E-07 | -4.92068E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.99 | mm | 0.02 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 9.52 | mm | 0.0381 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 19.16 | mm | 0.0766 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
