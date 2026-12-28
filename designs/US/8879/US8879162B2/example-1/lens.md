# Zoom lens, 6 elements, 4.9 to 18.76 mm, f/2.95 to 6.64

- lens: US8879162B2/example-1
- source: US8879162B2
- example: Example 1, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.9 to 18.76
- f_number: 2.95 to 6.64
- half_field_deg: 42.77 to 11.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 6 elements and 7 aspheric surfaces. The focal length is 4.9 to 18.76 mm at f/2.95
to 6.64, with a half field of 42.77 to 11.41 degrees. The table gives 3 positions.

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
| 1 | 4.9 | 2.95 | 42.775 | 10.85 | 2.47 | 3.78 |
| 2 | 9.34 | 4.17 | 22.355 | 4.56 | 7.94 | 3.28 |
| 3 | 18.76 | 6.64 | 11.41 | 0.75 | 17.9 | 3.26 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.345 | 0.93 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 5.151 | 1.33 | air | asphere |
| 3 | 7.164 | 1.44 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 12.958 | d4 | air | asphere |
| 5 | infinity | 0.74 | air | stop |
| 6 | 4.125 | 1.35 | 1.58313 / 59.46 | element 3, asphere |
| 7 | -12.794 | 0.1 | air | asphere |
| 8 | 7.081 | 1.21 | 1.58313 / 59.38 | element 4 |
| 9 | -14.51 | 0.4 | 1.64769 / 33.79 | element 5 |
| 10 | 2.942 | d10 | air |  |
| 11 | -37.664 | 1.53 | 1.53071 / 55.69 | element 6 |
| 12 | -7.566 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.3601E-03 | -4.6192E-05 | 7.502E-07 | -4.8879E-09 | 0 |
| 2 | -0.026 | 3.8234E-04 | 5.7961E-05 | -3.9982E-06 | 0 | 0 |
| 3 | 0 | -1.1955E-03 | 0 | 0 | 0 | 0 |
| 4 | 0 | -1.1511E-03 | -2.5454E-05 | 1.4556E-06 | -2.0994E-08 | 0 |
| 6 | 0 | -1.5789E-03 | -5.2949E-05 | 5.5816E-08 | -1.2858E-07 | 5.3006E-08 |
| 7 | 0 | 9.3538E-04 | -4.6631E-05 | 6.2867E-06 | 0 | 0 |
| 12 | 0 | 7.0716E-04 | -1.327E-05 | 3.9541E-07 | -3.9669E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 9.34 | mm | 0.0374 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 18.76 | mm | 0.075 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
