# Zoom lens, 14 elements, 77.53 to 290.11 mm, f/4.4 to 6.29

- lens: US7304805B2/example-6
- source: US7304805B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 77.53 to 290.11
- f_number: 4.4 to 6.29
- half_field_deg: 15.6 to 4.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 14 elements and one aspheric surface. The focal length is 77.53 to
290.11 mm at f/4.4 to 6.29, with a half field of 15.6 to 4.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 77.53 | 4.4 | 15.6 | 3 | 29.41 | 0.76 | 22.67 | 38.971856 |
| 2 | not given | not given | not given | 31.95 | 17.34 | 12.83 | 17.27 | 44.38551 |
| 3 | 290.11 | 6.29 | 4.25 | 58 | 1.4 | 28.77 | 1.65 | 60.019424 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.255 | 0.8 | 1.805181 / 25.4 | element 1 |
| 2 | 60.449 | 6.54 | 1.51633 / 64.2 | element 2 |
| 3 | 823.809 | 0.2 | air |  |
| 4 | 90.202 | 4.5 | 1.51633 / 64.2 | element 3 |
| 5 | 836.515 | d5 | air |  |
| 6 | -155.829 | 1.6 | 1.63555 / 22.7 | element 4, asphere |
| 7 | -65.459 | 3 | 1.834807 / 42.7 | element 5 |
| 8 | 30.405 | 6.39 | air |  |
| 9 | 43.038 | 3.26 | 1.846659 / 23.8 | element 6 |
| 10 | 196.468 | d10 | air |  |
| 11 | infinity | 10.19 | air | stop |
| 12 | -917.821 | 2.2 | 1.805181 / 25.4 | element 7 |
| 13 | 69.031 | 4.53 | 1.517417 / 52.4 | element 8 |
| 14 | -34.259 | d14 | air |  |
| 15 | 102.408 | 4.11 | 1.48749 / 70.2 | element 9 |
| 16 | -29.639 | 2.5 | 1.834 / 37.2 | element 10 |
| 17 | -118.233 | 9.42 | air |  |
| 18 | 58.509 | 3.56 | 1.571351 / 53 | element 11 |
| 19 | -82.582 | d19 | air |  |
| 20 | 58080.73 | 1.34 | 1.772499 / 49.6 | element 12 |
| 21 | 34.674 | 2.41 | air |  |
| 22 | -99.654 | 1.4 | 1.712995 / 53.8 | element 13 |
| 23 | 35.999 | 2.2 | 1.728249 / 28.5 | element 14 |
| 24 | -1453.857 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | 0 | -3.2343E-07 | -8.56937E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.53 | mm | 0.31 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 290.11 | mm | 1.16 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- The patent prints 149.98 mm for position 2, the geometric mean of the two ends. The printed spaces
  give 133.6 mm, with the lens in focus, so 149.98 is not the focal length at these spaces.
