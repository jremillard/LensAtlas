# Zoom lens, 16 elements, 14.7 to 51.1 mm, f/4.1 to 5.67

- lens: US6373638B1/embodiment-2
- source: US6373638B1
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.7 to 51.1
- f_number: 4.1 to 5.67
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Image taking optical system and reduction optical
system". It has 16 elements and 2 aspheric surfaces. The focal length is 14.7 to 51.1 mm at f/4.1 to
5.67. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.7 | 4.1 | not given | 1.87 | 9.767 | 5.4 | 4.18 | 2.519891 |
| 2 | 33.1 | 5.23 | not given | 14.942 | 4.197 | 1.669 | 17.541 | 2.487931 |
| 3 | 51.1 | 5.67 | not given | 22.023 | 1.78 | 1.089 | 22.191 | 2.506304 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.245 | 1.3 | 1.8335 / 21 | element 1 |
| 2 | 54.039 | 6.09 | 1.58913 / 61.11 | element 2 |
| 3 | -242.248 | 0.1 | air |  |
| 4 | 30.432 | 4.5 | 1.7545 / 51.57 | element 3 |
| 5 | 61.106 | d5 | air |  |
| 6 | 50.477 | 1 | 1.834 / 37.05 | element 4 |
| 7 | 10.3 | 4.8 | air |  |
| 8 | -37.077 | 1 | 1.7545 / 51.57 | element 5 |
| 9 | 19.409 | 0.21 | air |  |
| 10 | 16.272 | 3.7 | 1.7985 / 22.6 | element 6 |
| 11 | -42.917 | 0.917 | air |  |
| 12 | -16.998 | 1.3 | 1.6968 / 56.47 | element 7 |
| 13 | -83.356 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 24.573 | 3.2 | 1.6172 / 54 | element 8 |
| 16 | -28.989 | 0.1 | air |  |
| 17 | 28.797 | 4.8 | 1.5168 / 64.2 | element 9 |
| 18 | -12.357 | 1.339 | 1.80741 / 31.59 | element 10 |
| 19 | 105.532 | d19 | air |  |
| 20 | 28.973 | 4.76 | 1.58267 / 46.43 | element 11 |
| 21 | -19.633 | 1.588 | air |  |
| 22 | -167.579 | 0.04 | 1.5179 / 52.31 | element 12, asphere |
| 23 | -167.579 | 1.4 | 1.80741 / 31.59 | element 13 |
| 24 | 29.32 | d24 | air |  |
| 25 | 19.57 | 6.424 | 1.82999 / 41.82 | element 14 |
| 26 | -259.308 | 1.5 | 1.66132 / 29.01 | element 15 |
| 27 | 13.595 | 2.954 | air |  |
| 28 | 24.64 | 4.108 | 1.48749 / 70.44 | element 16 |
| 29 | 80.622 | 1.59 | air | asphere |
| 30 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | -0.9 | -1.1449E-04 | -4.0063E-07 | 1.9296E-12 | -8.055E-12 | 6.0989E-14 |
| 29 | -0.9 | 1.5479E-05 | -2.2815E-07 | 3.152E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.7 | mm | 0.0588 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 33.1 | mm | 0.132 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 51.1 | mm | 0.204 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
