# Zoom lens, 10 elements, 4.8 to 51.67 mm, f/2.89 to 4.66

- lens: US8411370B2/embodiment-2
- source: US8411370B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 51.67
- f_number: 2.89 to 4.66
- half_field_deg: 40.85 to 4.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 10
elements and 6 aspheric surfaces. The focal length is 4.8 to 51.67 mm at f/2.89 to 4.66, with a half
field of 40.85 to 4.21 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.89 | 40.85 | 0.35 | 10.55 | 4.917 | 5.194 |
| 2 | 15.54 | 3.81 | 14.01 | 10.049 | 3.481 | 6.498 | 9.752 |
| 3 | 51.67 | 4.66 | 4.21 | 19.152 | 0.4 | 16.447 | 4.464 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.75 | 0.7 | 1.92286 / 20.88 | element 1 |
| 2 | 26.121 | 2.268 | 1.59282 / 68.624 | element 2 |
| 3 | 499.927 | 0.15 | air |  |
| 4 | 21.631 | 2.025 | 1.72916 / 54.674 | element 3 |
| 5 | 67.685 | d5 | air |  |
| 6 | 795.746 | 0.4 | 1.80139 / 45.45 | element 4, asphere |
| 7 | 5.72 | 2.461 | air | asphere |
| 8 | -21.75 | 0.45 | 1.8042 / 46.503 | element 5 |
| 9 | 10.25 | 0.2 | air |  |
| 10 | 7.8 | 1.252 | 1.94595 / 17.98 | element 6, asphere |
| 11 | 22.185 | d11 | air | asphere |
| 12 | infinity | 0 | air | stop in the patent, stop |
| 13 | 4.672 | 2.15 | 1.68893 / 31.161 | element 7, asphere |
| 14 | 12.596 | 0.8 | 1.94595 / 17.98 | element 8 |
| 15 | 4.85 | 0.34 | air |  |
| 16 | 10.316 | 1.23 | 1.618 / 63.39 | element 9 |
| 17 | -10.316 | d17 | air |  |
| 18 | 10.717 | 1.575 | 1.4971 / 81.56 | element 10, asphere |
| 19 | 50 | d19 | air |  |
| 20 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 21 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 13.4053 | 2.22759E-03 | -1.11778E-04 | 2.25695E-06 | -1.8015E-08 |
| 7 | 0 | 2.19428E-03 | 1.9241E-05 | 4.09356E-06 | -4.54139E-07 |
| 10 | 1.71866 | -2.18187E-03 | 1.30981E-04 | -8.25137E-06 | 0 |
| 11 | 0 | -1.38097E-03 | 1.01622E-04 | -6.74912E-06 | 9.86458E-08 |
| 13 | 0 | -8.07334E-04 | -8.36065E-06 | -1.33902E-06 | 0 |
| 18 | 0 | -7.95246E-05 | 3.26402E-06 | -5.67677E-08 | -1.9457E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15.54 | mm | 0.0622 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 51.67 | mm | 0.207 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
