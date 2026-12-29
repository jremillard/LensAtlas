# Camera lens, 5 elements, 100 mm, f/3.3

- lens: US6600610B2/embodiment-1
- source: US6600610B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.3
- half_field_deg: 29.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Standard photographic lens". It has 5
elements and 2 aspheric surfaces. The focal length is 100 mm at f/3.3, with a half field of 29.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.3458 | 2.5119 | 1.63854 / 55.4 | element 1 |
| 2 | 34.1511 | 8.1368 | air |  |
| 3 | 30.4997 | 10.2124 | 1.49023 / 56.7 | element 2 |
| 4 | 80.2878 | 23.938 | air |  |
| 5 | infinity | 12.5593 | air | stop |
| 6 | -23.6408 | 2.7555 | 1.58364 / 30.3 | element 3, asphere |
| 7 | -732.0813 | 0.2713 | air | asphere |
| 8 | 275.4438 | 10.0474 | 1.77252 / 49.6 | element 4 |
| 9 | -31.1175 | 0.4421 | air |  |
| 10 | 44.9519 | 9.4948 | 1.80236 / 47.2 | element 5 |
| 11 | 39.4177 | 84.10159 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0.375363 | -9.7191E-08 | -4.9404E-10 | 5.7848E-15 | 1.446E-19 |
| 7 | 0.083701 | 3.2285E-06 | -5.4738E-10 | -6.6051E-15 | 1.08E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface with power |  | 84.102 | mm | 0.336 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
