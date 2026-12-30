# Optical disc lens or collimator, 5 elements, 38.283 to 77.789 mm, f/4.66 to 9.46

- lens: US6195210B1/embodiment-5
- source: US6195210B1
- example: Embodiment 5, in text.md
- type: optical disc lens or collimator
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.283 to 77.789
- f_number: 4.66 to 9.46
- half_field_deg: 0.78
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Image pickup lens
system and camera equipped with the same". It has 5 elements and 2 aspheric surfaces. The focal
length is 38.283 to 77.789 mm at f/4.66 to 9.46, with a half field of 0.78 degrees. The table gives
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
| 1 | 38.283 | 4.66 | 0.777 | 12.81 | 7.544901 |
| 2 | 57.245 | 6.97 | not given | 5.13 | 26.567872 |
| 3 | 77.789 | 9.46 | not given | 1.04 | 47.154743 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.174 | 1.12 | 1.49241 / 57.66 | element 1 |
| 2 | 48.767 | 1.36 | air | asphere |
| 3 | -113.092 | 1.18 | 1.56732 / 42.83 | element 2 |
| 4 | 9.101 | 12.02 | 1.51823 / 58.9 | element 3 |
| 5 | -13.049 | 0.9 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -150.666 | 2.52 | 1.52542 / 55.78 | element 4, asphere |
| 8 | -119.883 | 9.52 | air |  |
| 9 | -13.098 | 1.44 | 1.52542 / 55.78 | element 5 |
| 10 | -98.041 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 31.513 | 7.65671E-05 | 1.02719E-07 | 1.93022E-08 | -1.25252E-10 |
| 7 | -188.751 | 1.96376E-05 | -1.05546E-07 | 6.22736E-09 | -5.17359E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.283 | mm | 0.153 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 57.245 | mm | 0.229 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 77.789 | mm | 0.311 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
