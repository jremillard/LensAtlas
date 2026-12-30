# Optical disc lens or collimator, 5 elements, 39.197 to 77.831 mm, f/4.66 to 9.25

- lens: US6195210B1/embodiment-6
- source: US6195210B1
- example: Embodiment 6, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.197 to 77.831
- f_number: 4.66 to 9.25
- half_field_deg: 0.7
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Image pickup lens
system and camera equipped with the same". It has 5 elements and 2 aspheric surfaces. The focal
length is 39.197 to 77.831 mm at f/4.66 to 9.25, with a half field of 0.7 degrees. The table gives 3
positions.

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
| 1 | 39.197 | 4.66 | 0.7 | 10.63 | 9.733808 |
| 2 | 58.084 | 6.9 | not given | 4.57 | 28.057085 |
| 3 | 77.831 | 9.25 | not given | 1.37 | 47.278785 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.475 | 1.15 | 1.49241 / 57.66 | element 1 |
| 2 | 34.278 | 1.09 | air | asphere |
| 3 | 110.765 | 1.17 | 1.58144 / 40.75 | element 2 |
| 4 | 9.728 | 14.24 | 1.51823 / 58.9 | element 3 |
| 5 | -13.919 | 0.66 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -92.368 | 2.01 | 1.52542 / 55.78 | element 4, asphere |
| 8 | -72.934 | 6.85 | air |  |
| 9 | -9.779 | 1.95 | 1.52542 / 55.78 | element 5 |
| 10 | -38.676 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 11.197 | 6.0027E-05 | -3.05236E-07 | 2.07453E-08 | -1.43124E-10 |
| 7 | 48.884 | 6.98327E-05 | 9.28357E-08 | 1.12336E-08 | -1.16429E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.197 | mm | 0.157 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 58.084 | mm | 0.232 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 77.831 | mm | 0.311 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
