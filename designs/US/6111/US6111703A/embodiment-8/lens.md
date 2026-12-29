# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US6111703A/embodiment-8
- source: US6111703A
- example: Embodiment 8, in text.md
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
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.146 | 8 | 1.72916 / 54.7 | element 1 |
| 2 | 64.509 | 4.54 | air |  |
| 3 | -178.545 | 3.13 | 1.6398 / 34.46 | element 2, asphere |
| 4 | 66.155 | 3.9 | air |  |
| 5 | infinity | 2.45 | air | stop |
| 6 | 70.521 | 6.71 | 1.60562 / 43.7 | element 3 |
| 7 | 26.82 | 17 | 1.741 / 52.64 | element 4 |
| 8 | -108.095 | 17.98 | air |  |
| 9 | -26.143 | 5.98 | 1.52542 / 55.78 | element 5 |
| 10 | -45.155 | 48.962916 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.788 | -6.94341E-07 | 3.69326E-10 | -4.49219E-12 | 6.73436E-15 |
| 10 | -1.093 | 1.83486E-06 | 1.40753E-09 | -4.9295E-13 | 1.53272E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
