# Zoom lens, 7 elements, 21.9 to 56.1 mm, f/5.1 to 7.1

- lens: US6181484B1/embodiment-1
- source: US6181484B1
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.9 to 56.1
- f_number: 5.1 to 7.1
- half_field_deg: 38.25 to 17.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Compact two-group wide-angle zoom
lens". It has 7 elements and 5 aspheric surfaces. The focal length is 21.9 to 56.1 mm at f/5.1 to
7.1, with a half field of 38.25 to 17.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 1.485 behind surface 4, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 21.9 | 5.1 | 38.25 | 6.2 | 4.251369 |
| 2 | 56.1 | 7.1 | 17.1 | 0.77 | 32.881854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.689 | 1.47 | 1.84665 / 26.9 | element 1 |
| 2 | -14.998 | 0.1 | air |  |
| 3 | 16.224 | 2.37 | 1.58913 / 61.2 | element 2, asphere |
| 4 | 47.351 | 2.97 | air | asphere |
| 5 | infinity | 1.54 | 1.48749 / 70.4 | element 3 |
| 6 | -33.386 | 0.1 | air |  |
| 7 | 23.737 | 2.53 | 1.48749 / 70.4 | element 4 |
| 8 | -19.488 | d8 | air | asphere |
| 9 | -13.358 | 1.45 | 1.49023 / 57.5 | element 5, asphere |
| 10 | -19.745 | 0.1 | air | asphere |
| 11 | -148.94 | 1.6 | 1.80518 / 25.5 | element 6 |
| 12 | -41.459 | 3.36 | air |  |
| 13 | -7.409 | 1.01 | 1.8155 / 44.4 | element 7 |
| 14 | -27.964 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.58852 | -5.28961E-05 | 4.14231E-06 | 1.85178E-10 | 7.65831E-11 |
| 4 | 0.39968 | 9.42627E-06 | 6.48244E-06 | 1.39374E-08 | 5.72503E-10 |
| 8 | 4.1999 | 1.30549E-04 | 8.6349E-07 | -4.22957E-08 | -4.40237E-10 |
| 9 | 2.49034 | 7.22814E-04 | 4.30777E-07 | -9.81102E-09 | -1.60338E-09 |
| 10 | 7.74971 | 4.79624E-04 | 1.2786E-07 | -8.69028E-08 | 8.74971E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.9 | mm | 0.0876 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 56.1 | mm | 0.224 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the shutter, which is the stop, between the parts G1A and G1B of the first
  lens group, in the space behind surface 4. Its place there is not printed, so the middle is taken.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
