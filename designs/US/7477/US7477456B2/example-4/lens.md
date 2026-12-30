# Zoom lens, 7 elements, 6.49 to 18.5 mm, f/3.18 to 5.54

- lens: US7477456B2/example-4
- source: US7477456B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 18.5
- f_number: 3.18 to 5.54
- half_field_deg: 31.2 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 7 elements and 6
aspheric surfaces. The focal length is 6.49 to 18.5 mm at f/3.18 to 5.54, with a half field of 31.2
to 11.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: behind surface 4, at the distance s4 in the table, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | s4 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | 3.18 | 31.2 | 15.67 | 15.17 | 6.12 | 1.87 | 0.41663 |
| 2 | 11 | not given | not given | 7.07 | 6.57 | 10.49 | 2.02 | 0.39745 |
| 3 | 18.5 | 5.54 | 11.2 | 2.11 | 1.61 | 18 | 2.21 | 0.35486 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -835.437 | 1.2 | 1.525 / 56.0 | element 1, asphere |
| 2 | 4.701 | 1.88 | air | asphere |
| 3 | 7.407 | 1.74 | 1.699 / 30.1 | element 2 |
| 4 | 13.260 | d4 | air |  |
| 5 | 11.360 | 1.18 | 1.816 / 46.6 | element 3 |
| 6 | -56.655 | 0.15 | air |  |
| 7 | 4.969 | 1.45 | 1.729 / 54.7 | element 4 |
| 8 | 15.453 | 0.8 | 1.847 / 23.8 | element 5 |
| 9 | 4.038 | 0.96 | air |  |
| 10 | -16.688 | 0.8 | 1.525 / 56.0 | element 6, asphere |
| 11 | -22.467 | d11 | air | asphere |
| 12 | 14.131 | 1.81 | 1.525 / 56.0 | element 7, asphere |
| 13 | -16.407 | d13 | air | asphere |
| 14 | infinity | 0.39 | 1.549 / 67.0 | prism, filter or cover glass |
| 15 | infinity | 0.67 | air |  |
| 16 | infinity | 0.5 | 1.516 / 64.1 | prism, filter or cover glass |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.5558E-04 | 6.1766E-06 | 5.5896E-08 | -6.9081E-09 | 9.8435E-11 | 0 |
| 2 | -0.1353 | -6.2698E-04 | -1.1759E-05 | 1.702E-07 | -4.0576E-08 | 1.4775E-09 | -1.0608E-10 |
| 10 | 18.16 | 1.1467E-03 | 2.5684E-04 | -7.47E-05 | 1.0449E-05 | 0 | 0 |
| 11 | -20 | 1.5821E-03 | 1.6778E-04 | -2.4279E-05 | 4.0813E-06 | 0 | 0 |
| 12 | 0 | -4.4939E-04 | 2.8532E-05 | -2.2036E-06 | 5.9952E-08 | -1.2596E-09 | 0 |
| 13 | 0 | -2.76E-04 | 2.4253E-05 | -1.6409E-06 | 3.2566E-08 | -6.8583E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11 | mm | 0.044 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 18.5 | mm | 0.074 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- F-number (3.18 to 5.54) and full field (62.4 to 22.4 degrees) are printed only for the two ends of
  the zoom range.
- The text gives the place of the stop: 0.50 mm forward from the 5th surface.
