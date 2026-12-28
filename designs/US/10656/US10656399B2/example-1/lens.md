# Zoom lens, 18 elements, 4.85 to 173.88 mm, f/1.67 to 3.93

- lens: US10656399B2/example-1
- source: US10656399B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.85 to 173.88
- f_number: 1.67 to 3.93
- half_field_deg: 32.7 to 1.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Variable magnification optical system and image
pickup apparatus using the same". It has 18 elements and 5 aspheric surfaces. The focal length is
4.85 to 173.88 mm at f/1.67 to 3.93, with a half field of 32.7 to 1.02 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d17 | d25 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 4.85 | 1.67 | 32.695 | 0.6 | 47.36 | 19.09 | 6.28 |
| 2 | 28.45 | 2.85 | 6.17 | 32.65 | 15.31 | 7.67 | 17.7 |
| 3 | 173.88 | 3.93 | 1.025 | 46.79 | 1.17 | 17.59 | 7.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 332.115 | 1.46 | 1.788 / 47.37 | element 1 |
| 2 | 71.806 | 11.06 | 1.43875 / 94.93 | element 2 |
| 3 | -226.752 | 0.2 | air |  |
| 4 | 93.546 | 6.39 | 1.43875 / 94.93 | element 3 |
| 5 | -15000 | 0.1 | air |  |
| 6 | 68.619 | 1 | 1.6935 / 53.21 | element 4 |
| 7 | 45.383 | 7.25 | 1.43875 / 94.93 | element 5 |
| 8 | 199.249 | 0.1 | air |  |
| 9 | 39.454 | 5.81 | 1.43875 / 94.93 | element 6 |
| 10 | 198.187 | d10 | air |  |
| 11 | 169.894 | 1.1 | 1.7645 / 49.09 | element 7, asphere |
| 12 | 7.316 | 4.5 | air |  |
| 13 | -13.223 | 0.5 | 1.7725 / 49.6 | element 8 |
| 14 | 819.769 | 0.54 | air |  |
| 15 | 26.168 | 3 | 1.84666 / 23.78 | element 9 |
| 16 | -29.385 | 0.5 | 1.72916 / 54.68 | element 10 |
| 17 | 523.792 | d17 | air |  |
| 18 | infinity | 1.2 | air | stop |
| 19 | 18.843 | 5 | 1.497 / 81.54 | element 11, asphere |
| 20 | -72.173 | 0.66 | air | asphere |
| 21 | 195.234 | 0.7 | 1.90043 / 37.37 | element 12 |
| 22 | 70 | 3.7 | 1.497 / 81.61 | element 13 |
| 23 | -24.09 | 0.2 | air |  |
| 24 | 97.562 | 0.6 | 1.7725 / 49.6 | element 14 |
| 25 | 22 | d25 | air |  |
| 26 | 19.24 | 5.3 | 1.43875 / 94.93 | element 15, asphere |
| 27 | -17.69 | 0.6 | 1.84666 / 23.78 | element 16 |
| 28 | -22.901 | d28 | air |  |
| 29 | 50.73 | 0.7 | 1.883 / 40.76 | element 17, asphere |
| 30 | 8.671 | 3.39 | 1.53172 / 48.84 | element 18 |
| 31 | -19.941 | 5.21 | air |  |
| 32 | infinity | 2.1 | 1.51633 / 64.14 |  |
| 33 | infinity | 1.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 5.49956E-05 | -3.4766E-07 | 5.13183E-10 |
| 19 | 0 | -2.2445E-05 | 1.50738E-07 | 0 |
| 20 | 0 | 4.37691E-05 | 2.1357E-07 | 0 |
| 26 | 0 | -2.90968E-05 | 0 | 0 |
| 29 | 0 | -3.96199E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.85 | mm | 0.0194 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.695 deg, position 1 | 3.2 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 28.45 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 173.88 | mm | 0.696 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
