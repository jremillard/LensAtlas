# Zoom lens, 12 elements, 1.66 to 16.57 mm, f/1.75 to 2.07

- lens: US7463427B2/embodiment-3
- source: US7463427B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.66 to 16.57
- f_number: 1.75 to 2.07
- half_field_deg: 38.1 to 3.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 12
elements and 3 aspheric surfaces. The focal length is 1.66 to 16.57 mm at f/1.75 to 2.07, with a
half field of 38.1 to 3.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1.66 | 1.75 | 38.1 | 0.6695 | 11.5083 | 3.6681 | 4.8648 |
| 2 | 5.24 | 1.93 | 12.1 | 7.2471 | 4.9262 | 1.9519 | 6.5809 |
| 3 | 16.57 | 2.07 | 3.85 | 11.3733 | 0.8 | 1.4864 | 7.0464 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.447 | 0.8 | 1.883 / 40.8 | element 1 |
| 2 | 23.1427 | 1.6311 | air |  |
| 3 | infinity | 7.158 | 1.83481 / 42.7 | element 2 |
| 4 | -16.6167 | 0.3103 | air |  |
| 5 | 22.9139 | 0.6 | 1.84666 / 23.8 | element 3 |
| 6 | 11.9511 | 1.9324 | 1.58913 / 61.2 | element 4 |
| 7 | 35.9589 | 0.1 | air |  |
| 8 | 11.7395 | 1.9198 | 1.6935 / 53.3 | element 5, asphere |
| 9 | 79.5152 | d9 | air |  |
| 10 | 9.8681 | 0.6 | 1.883 / 40.8 | element 6 |
| 11 | 4.0479 | 1.7056 | air |  |
| 12 | -4.6659 | 0.6353 | 1.7725 / 49.6 | element 7 |
| 13 | 4.4788 | 1.119 | 1.84666 / 23.8 | element 8 |
| 14 | 741.4375 | d14 | air |  |
| 15 | 7.8454 | 1.3359 | 1.58313 / 59.5 | element 9, asphere |
| 16 | -78.4964 | 1.0464 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 8.6702 | 0.7772 | 1.58313 / 59.5 | element 10, asphere |
| 19 | infinity | 0.55 | 1.84666 / 23.8 | element 11 |
| 20 | 6.1465 | 1.6626 | 1.6968 / 55.5 | element 12 |
| 21 | -7.7211 | d21 | air |  |
| 22 | infinity | 0.81 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -5.4E-06 | 1.8E-07 | -6.2E-09 | 1.2E-10 |
| 15 | 0 | -3.3E-04 | -6.8E-05 | 8.6E-06 | -4.8E-07 |
| 18 | 0 | -1.5E-03 | 3.7E-05 | -8.2E-06 | 5.8E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.66 | mm | 0.00664 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 5.24 | mm | 0.021 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 16.57 | mm | 0.0663 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints -0.54 x 10^-3 for A4 of surface 8. With it the lens has no image at position 3.
  With -0.54 x 10^-5 real rays focus at all three positions, so that is taken: the exponent is a
  misprint.
