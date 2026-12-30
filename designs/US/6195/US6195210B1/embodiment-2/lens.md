# Optical disc lens or collimator, 5 elements, 39.199 to 73.619 mm, f/4.66 to 8.75

- lens: US6195210B1/embodiment-2
- source: US6195210B1
- example: Embodiment 2, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.199 to 73.619
- f_number: 4.66 to 8.75
- half_field_deg: 0.69
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Image pickup lens
system and camera equipped with the same". It has 5 elements and 2 aspheric surfaces. The focal
length is 39.199 to 73.619 mm at f/4.66 to 8.75, with a half field of 0.69 degrees. The table gives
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
| 1 | 39.199 | 4.66 | 0.692 | 10.5 | 10.180142 |
| 2 | 56.941 | 6.77 | not given | 4.67 | 27.864849 |
| 3 | 73.619 | 8.75 | not given | 1.75 | 44.495254 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.546 | 1.6 | 1.49241 / 57.66 | element 1 |
| 2 | 32.022 | 1.37 | air | asphere |
| 3 | 293.857 | 1.09 | 1.58144 / 40.75 | element 2 |
| 4 | 9.742 | 12.14 | 1.51823 / 58.9 | element 3 |
| 5 | -12.946 | 0.61 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -53.632 | 2.4 | 1.49241 / 57.66 | element 4, asphere |
| 8 | -47.031 | 6.97 | air |  |
| 9 | -10 | 1.91 | 1.52542 / 55.78 | element 5 |
| 10 | -39.042 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 15.254 | 6.05242E-05 | -4.37391E-07 | 3.29439E-08 | -3.79858E-10 |
| 7 | 41.974 | 9.80863E-05 | 2.43358E-07 | 1.56958E-08 | -6.23347E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.199 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 56.941 | mm | 0.228 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 73.619 | mm | 0.294 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
