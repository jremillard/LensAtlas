# Zoom lens, 12 elements, 6.052 to 29.942 mm, f/3.62 to 5.99

- lens: US8018659B2/example-2
- source: US8018659B2
- example: Numerical Example 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.052 to 29.942
- f_number: 3.62 to 5.99
- half_field_deg: 37.7 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 12 elements and 6 aspheric surfaces. The focal
length is 6.052 to 29.942 mm at f/3.62 to 5.99, with a half field of 37.7 to 7.2 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05208 | 3.6157 | 37.7 | 0.75667 | 8.0718 | 6.03497 | 2.8491 | 4.19091 |
| 2 | 13.55155 | 3.7189 | 14.7 | 5.82465 | 3.11695 | 5.73281 | 2.63714 | 4.62924 |
| 3 | 29.94187 | 5.9893 | 7.2 | 7.54587 | 1.2844 | 1.16377 | 10.406 | 1.50508 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.3238 | 9.8 | 2.14352 / 17.77 | element 1, asphere |
| 2 | infinity | 0.2 | air |  |
| 3 | 34.3707 | 1.8 | 1.7432 / 49.34 | element 2 |
| 4 | -27.66 | 0.15 | air |  |
| 5 | 16.2455 | 1.8 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 443.7227 | d6 | air |  |
| 7 | -36.4769 | 0.5 | 1.83481 / 42.71 | element 4 |
| 8 | 8.8033 | 1.1 | air | asphere |
| 9 | -13.3508 | 0.5 | 1.7432 / 49.34 | element 5 |
| 10 | 9.6375 | 1.5 | 1.94595 / 17.98 | element 6 |
| 11 | 218.5437 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 5.4139 | 2.5 | 1.83481 / 42.71 | element 7, asphere |
| 14 | -13.444 | 0.15 | air | asphere |
| 15 | 13.3578 | 1.6 | 1.6968 / 55.53 | element 8 |
| 16 | -9.4078 | 0.5 | 2.00069 / 25.46 | element 9 |
| 17 | 3.7083 | d17 | air |  |
| 18 | 20.2513 | 1.6 | 1.5254 / 56.25 | element 10, asphere |
| 19 | -35.3212 | d19 | air |  |
| 20 | 55.8049 | 0.6 | 2.00069 / 25.46 | element 11 |
| 21 | 14.7895 | 2 | 1.51633 / 64.14 | element 12 |
| 22 | -10.2755 | 0.6 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5012 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.041 | 9.1093E-05 | -8.5914E-07 | 4.4127E-09 |
| 5 | -0.0773 | -9.7118E-05 | 2.4199E-07 | -4.5197E-09 |
| 8 | -0.8913 | -2.9868E-04 | 4.4157E-05 | -1.4936E-06 |
| 13 | -0.5894 | -1.9802E-04 | 1.2496E-05 | -1.4038E-06 |
| 14 | -0.7744 | 8.1519E-04 | -1.5789E-05 | -8.8242E-07 |
| 18 | -1.0392 | -1.5744E-04 | 2.3284E-05 | -9.2861E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05208 | mm | 0.0242 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50125 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.7 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 13.55155 | mm | 0.0542 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.50125 | mm | 0.00678 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.7 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 29.94187 | mm | 0.12 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50125 | mm | 0.015 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_2` (calculated 0.528412): patent repeats one BF (the last thickness) for
  all positions; the middle-position spaces put the paraxial focus at 0.528.
