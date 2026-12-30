# Zoom lens, 5 elements, 5.95 to 17.1 mm, f/3.05 to 5.3

- lens: US7414665B2/example-9
- source: US7414665B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 17.1
- f_number: 3.05 to 5.3
- half_field_deg: 32.22 to 11.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Imaging system". It has 5 elements and 3
aspheric surfaces. The focal length is 5.95 to 17.1 mm at f/3.05 to 5.3, with a half field of 32.22
to 11.91 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 5.95 | 3.05 | 32.22 | 13.06 | 8.41 |
| 2 | 10.09 | 3.88 | 19.82 | 6.02 | 12.17 |
| 3 | 17.1 | 5.3 | 11.91 | 1.87 | 18.56 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.425 | 1.2 | 1.8061 / 40.92 | element 1 |
| 2 | 4.34 | 2.33 | air | asphere |
| 3 | 8.271 | 1.62 | 1.84666 / 23.78 | element 2 |
| 4 | 16.244 | d4 | air |  |
| 5 | infinity | -0.69 | air | stop |
| 6 | 4.921 | 3.18 | 1.58313 / 59.38 | element 3, asphere |
| 7 | 7.888 | 1.19 | 1.84666 / 23.78 | element 4 |
| 8 | 4 | 2.21 | 1.51633 / 64.14 | element 5 |
| 9 | -18.22 | d9 | air | asphere |
| 10 | infinity | 1.4 | 1.51633 / 64.14 |  |
| 11 | infinity | 1.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.616 | 4.19816E-05 | 3.00998E-06 | -5.10775E-07 | 1.2572E-08 |
| 6 | -1.054 | 5.11035E-04 | 5.9852E-05 | -7.4693E-06 | 4.30043E-07 |
| 9 | -3.568 | 1.01719E-03 | 2.9817E-04 | -5.10422E-05 | 5.07257E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 10.09 | mm | 0.0404 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 17.1 | mm | 0.0684 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
