# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US6111703A/embodiment-10
- source: US6111703A
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Image pickup optical system". It has 5
elements and 2 aspheric surfaces. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.633 | 8.05 | 1.788 / 47.37 | element 1 |
| 2 | 63.557 | 6.3 | air |  |
| 3 | -147.618 | 3.12 | 1.69895 / 30.13 | element 2 |
| 4 | 72.567 | 4.03 | air |  |
| 5 | infinity | 5.58 | air | stop |
| 6 | 46.53 | 3.5 | 1.6668 / 33.05 | element 3 |
| 7 | 31.504 | 18.2 | 1.734 / 51.47 | element 4 |
| 8 | -178.897 | 17.93 | air | asphere |
| 9 | -25.459 | 3.5 | 1.52542 / 55.78 | element 5 |
| 10 | -44.257 | 46.509586 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.015 | 1.12313E-06 | -1.47737E-09 | 3.3832E-12 | -1.36332E-14 |
| 10 | -0.312 | 1.08054E-06 | 2.28588E-09 | -4.77719E-13 | 3.83726E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
