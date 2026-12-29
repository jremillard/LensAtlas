# Zoom lens, 11 elements, 16.74 to 26.7 mm, f/2.2 to 2.64

- lens: US7489449B2/table-11
- source: US7489449B2
- example: Table 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.74 to 26.7
- f_number: 2.2 to 2.64
- half_field_deg: 33.7 to 22.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens for projection and projection display
device". It has 11 elements and 2 aspheric surfaces. The focal length is 16.74 to 26.7 mm at f/2.2
to 2.64, with a half field of 33.7 to 22.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d11 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.74 | 2.2 | 33.7 | 20.07 | 19.91 | 1.02 | 34.8 | 0.531026 |
| 2 | 21.15 | 2.4 | 27.65 | 10.82 | 19.49 | 2.78 | 39.8 | 0.434454 |
| 3 | 26.7 | 2.64 | 22.35 | 4.7 | 16.48 | 5.01 | 45.31 | 0.301638 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.441 | 5.69 | 1.5168 / 64.2 | element 1 |
| 2 | 302.267 | 0.5 | air |  |
| 3 | 42.267 | 1.8 | 1.7725 / 49.6 | element 2 |
| 4 | 20.479 | 5.18 | air |  |
| 5 | 71.66 | 1.6 | 1.7725 / 49.6 | element 3 |
| 6 | 22.791 | 4.08 | air |  |
| 7 | 306.191 | 3.2 | 1.84666 / 23.8 | element 4 |
| 8 | -86.088 | 1.5 | 1.60311 / 60.7 | element 5 |
| 9 | 38.378 | d9 | air |  |
| 10 | 38.287 | 4.39 | 1.60342 / 38 | element 6 |
| 11 | -198.301 | d11 | air |  |
| 12 | 24.943 | 4.93 | 1.56384 / 60.8 | element 7 |
| 13 | -59.692 | d13 | air |  |
| 14 | 68.066 | 1.2 | 1.68893 / 31.1 | element 8, asphere |
| 15 | 21.35 | 3.54 | air | asphere |
| 16 | -22.796 | 1.2 | 1.84666 / 23.8 | element 9 |
| 17 | 64.532 | 0.2 | air |  |
| 18 | 89.912 | 4.92 | 1.6779 / 55.3 | element 10 |
| 19 | -26.721 | 0.2 | air |  |
| 20 | 170.625 | 4.75 | 1.6727 / 32.2 | element 11 |
| 21 | -25.381 | d21 | air |  |
| 22 | infinity | 1.05 | 1.50847 / 61.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | -1 | -7.5609207E-05 | -7.4010104E-05 | -1.7573032E-06 | 1.2508684E-07 | 1.3596765E-08 | 3.5007261E-10 | -5.3632157E-11 |
| 15 | -1 | -8.8458449E-05 | -3.6003689E-05 | -1.14971E-06 | 3.9525513E-08 | 9.2122059E-09 | 7.9745206E-10 | 9.7049638E-12 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 14 | -9.3218004E-12 | -8.4612049E-13 | -3.8671459E-14 | 3.4331259E-15 | 1.2870618E-15 | 2.4291147E-16 | -2.4917516E-17 |
| 15 | 2.4198405E-12 | -2.1165429E-12 | 3.4360563E-14 | 1.0178094E-14 | -9.701264E-16 | -8.2429488E-16 | 9.8304623E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.74 | mm | 0.067 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 21.15 | mm | 0.0846 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 26.7 | mm | 0.107 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
