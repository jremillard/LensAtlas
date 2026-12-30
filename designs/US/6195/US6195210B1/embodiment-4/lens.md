# Optical disc lens or collimator, 5 elements, 39.028 to 77.345 mm, f/4.66 to 9.23

- lens: US6195210B1/embodiment-4
- source: US6195210B1
- example: Embodiment 4, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.028 to 77.345
- f_number: 4.66 to 9.23
- half_field_deg: 0.65
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Image pickup lens
system and camera equipped with the same". It has 5 elements and 2 aspheric surfaces. The focal
length is 39.028 to 77.345 mm at f/4.66 to 9.23, with a half field of 0.65 degrees. The table gives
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
| 1 | 39.028 | 4.66 | 0.646 | 9.36 | 11.261332 |
| 2 | 56.027 | 6.69 | not given | 4.49 | 28.026319 |
| 3 | 77.345 | 9.23 | not given | 1.41 | 49.04435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.56 | 1.17 | 1.49241 / 57.66 | element 1 |
| 2 | 37.87 | 1.82 | air | asphere |
| 3 | infinity | 1.31 | 1.58144 / 40.75 | element 2 |
| 4 | 10.474 | 9.31 | 1.51823 / 58.9 | element 3 |
| 5 | -11.804 | 0.25 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -48.683 | 3.29 | 1.52542 / 55.78 | element 4, asphere |
| 8 | -41.739 | 6.03 | air |  |
| 9 | -9.645 | 2.43 | 1.52542 / 55.78 | element 5 |
| 10 | -45.255 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 27.068 | 8.42634E-05 | 4.83586E-07 | 2.5459E-08 | -3.4174E-10 |
| 7 | 29.223 | 9.81398E-05 | 4.45386E-08 | 3.94165E-08 | -5.22984E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.028 | mm | 0.156 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 56.027 | mm | 0.224 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 77.345 | mm | 0.309 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
