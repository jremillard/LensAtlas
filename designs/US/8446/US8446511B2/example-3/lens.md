# Zoom lens, 11 elements, 14.286 to 40.646 mm, f/3.46 to 5.76

- lens: US8446511B2/example-3
- source: US8446511B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.286 to 40.646
- f_number: 3.46 to 5.76
- half_field_deg: 40.1 to 14.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 11 elements and 5 aspheric surfaces. The focal length
is 14.286 to 40.646 mm at f/3.46 to 5.76, with a half field of 40.1 to 14.45 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d18 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.28613 | 3.4631 | 40.1 | 0.68512 | 25.8878 | 10.85526 | 1.77452 | 12.92301 |
| 2 | 24.22181 | 3.7093 | 23.55 | 12.40038 | 4.96713 | 14.37143 | 0.88219 | 20.0277 |
| 3 | 40.6461 | 5.7579 | 14.45 | 17.47148 | 3.51471 | 1.41718 | 2.12217 | 27.66855 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.1725 | 1.5 | 1.94595 / 17.98 | element 1 |
| 2 | 64.2611 | 4.5 | 1.6968 / 55.53 | element 2 |
| 3 | -35400 | d3 | air |  |
| 4 | -1705.6554 | 1.2 | 1.79952 / 42.22 | element 3 |
| 5 | 14.8599 | 5.3066 | air |  |
| 6 | 46.5893 | 1.1 | 1.6935 / 53.2 | element 4, asphere |
| 7 | 21.5202 | 2.217 | air |  |
| 8 | 24.747 | 3.5 | 1.84666 / 23.78 | element 5 |
| 9 | 92.1471 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 17.8917 | 2.4 | 1.76802 / 49.24 | element 6, asphere |
| 12 | 29.4476 | 4.1144 | air |  |
| 13 | 10.4931 | 6 | 1.497 / 81.54 | element 7, asphere |
| 14 | -16.518 | 0.0826 | air | asphere |
| 15 | -52.074 | 1 | 1.8 / 29.84 | element 8 |
| 16 | 13.8317 | 3.5271 | air |  |
| 17 | 83.9594 | 2.2 | 1.7725 / 49.6 | element 9 |
| 18 | -45.3905 | d18 | air |  |
| 19 | 42.5129 | 1 | 1.7725 / 49.6 | element 10 |
| 20 | 14.4299 | 1 | 1.63387 / 23.38 | element 11 |
| 21 | 21.7322 | d21 | air | asphere |
| 22 | infinity | 4.2 | 1.51633 / 64.14 |  |
| 23 | infinity | 1.914 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.9265E-05 | -6.2937E-09 | 4.6374E-10 | 0 |
| 11 | 0 | 3.2099E-05 | -1.3503E-07 | -3.0828E-09 | 3.274E-11 |
| 13 | 0 | -1.4389E-04 | -3.7673E-07 | -1.0129E-09 | 0 |
| 14 | 0 | 1.7473E-04 | -1.1789E-06 | 1.0866E-08 | 0 |
| 21 | 0 | 1.1147E-07 | 1.2507E-07 | -6.9935E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.28613 | mm | 0.0571 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.1 deg, position 1 | 10.8 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 24.22181 | mm | 0.0969 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 40.6461 | mm | 0.163 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
