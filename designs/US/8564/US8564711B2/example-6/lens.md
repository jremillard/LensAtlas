# Zoom lens, 11 elements, 4.59 to 105.77 mm, f/3.33 to 6.61

- lens: US8564711B2/example-6
- source: US8564711B2
- example: Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.59 to 105.77
- f_number: 3.33 to 6.61
- half_field_deg: 44.02 to 2.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 6 aspheric surfaces. The focal length is 4.59 to 105.77 mm at
f/3.33 to 6.61, with a half field of 44.02 to 2.03 degrees. The table gives 5 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.59 | 3.33 | 44.02 | 0.3 | 19.68 | 4.21 | 2.27 | 5.01 |
| 2 | 9.55 | 4.37 | 21.57 | 6.31 | 12.43 | 6.03 | 6.36 | 4.6 |
| 3 | 19.73 | 5.29 | 10.645 | 14.27 | 7.8 | 8.89 | 7.64 | 3.81 |
| 4 | 45.12 | 6.64 | 4.735 | 21.51 | 4.24 | 11.99 | 9.8 | 3 |
| 5 | 105.77 | 6.61 | 2.03 | 29 | 1.2 | 10.15 | 11.84 | 3.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.685 | 1 | 1.91082 / 35.25 | element 1 |
| 2 | 27.784 | 0.1 | air |  |
| 3 | 28.551 | 3.25 | 1.497 / 81.61 | element 2 |
| 4 | -139.32 | 0.15 | air |  |
| 5 | 22.304 | 2.3 | 1.497 / 81.61 | element 3 |
| 6 | 92.726 | d6 | air |  |
| 7 | 39.991 | 0.4 | 1.883 / 40.76 | element 4 |
| 8 | 6.211 | 2.95 | air |  |
| 9 | -9.818 | 0.4 | 1.7432 / 49.34 | element 5, asphere |
| 10 | 23.762 | 0.3 | air | asphere |
| 11 | 14.946 | 1.53 | 1.94595 / 17.98 | element 6 |
| 12 | infinity | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 7.032 | 2.5 | 1.58913 / 61.25 | element 7, asphere |
| 15 | -239.72 | 0.8 | air | asphere |
| 16 | 25.427 | 0.4 | 1.91082 / 35.25 | element 8 |
| 17 | 5.2 | 2.8 | 1.58313 / 59.38 | element 9 |
| 18 | -11.329 | d18 | air |  |
| 19 | -48.598 | 0.6 | 1.6223 / 53.17 | element 10 |
| 20 | 8.436 | d20 | air |  |
| 21 | 20.654 | 2.6 | 1.497 / 81.61 | element 11, asphere |
| 22 | -11.917 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 1.34E-08 | -1.2E-07 | 5.83E-08 |
| 10 | 0 | 5.17E-05 | 6.68E-06 | -3.99E-08 |
| 14 | 0 | -2.29E-04 | 3.34E-06 | -1.08E-07 |
| 15 | 0 | 3.32E-04 | 5.81E-07 | -6.1E-08 |
| 21 | 0 | 3.17E-05 | 2.81E-12 | 0 |
| 22 | 0 | 2.47E-04 | 3.25E-07 | -6.58E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.59 | mm | 0.0184 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.02 deg, position 1 | 3.86 | mm | 0.0772 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 9.55 | mm | 0.0382 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 19.73 | mm | 0.0789 | printed | TABLE-US-00006 or the text next to it |
| f_4 | focal length | position 4 | 45.12 | mm | 0.18 | printed | TABLE-US-00006 or the text next to it |
| f_5 | focal length | position 5 | 105.77 | mm | 0.423 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
