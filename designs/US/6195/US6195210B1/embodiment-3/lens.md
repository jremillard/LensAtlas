# Optical disc lens or collimator, 5 elements, 38.894 to 73.607 mm, f/4.66 to 8.82

- lens: US6195210B1/embodiment-3
- source: US6195210B1
- example: Embodiment 3, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.894 to 73.607
- f_number: 4.66 to 8.82
- half_field_deg: 0.69
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Image pickup lens
system and camera equipped with the same". It has 5 elements and 2 aspheric surfaces. The focal
length is 38.894 to 73.607 mm at f/4.66 to 8.82, with a half field of 0.69 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 38.894 | 4.66 | 0.691 | 10.45 | 10.656724 |
| 2 | 57.79 | 6.92 | not given | 4.47 | 29.249295 |
| 3 | 73.607 | 8.82 | not given | 1.83 | 44.784036 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.743 | 2.1 | 1.49241 / 57.66 | element 1 |
| 2 | 34.714 | 1.56 | air | asphere |
| 3 | 330.314 | 1.32 | 1.60342 / 38.03 | element 2 |
| 4 | 8.291 | 11.9 | 1.51742 / 52.43 | element 3 |
| 5 | -12.343 | 0.63 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -42.678 | 2.02 | 1.49241 / 57.66 | element 4, asphere |
| 8 | -34.045 | 6.67 | air |  |
| 9 | -10.065 | 1.52 | 1.52542 / 55.78 | element 5 |
| 10 | -50.103 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 14.925 | 6.94771E-05 | -8.30869E-09 | 2.25167E-08 | -1.19791E-10 |
| 7 | 27.478 | 1.11705E-04 | 2.07922E-07 | 2.09262E-08 | -6.64371E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.894 | mm | 0.156 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 57.79 | mm | 0.231 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 73.607 | mm | 0.294 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
