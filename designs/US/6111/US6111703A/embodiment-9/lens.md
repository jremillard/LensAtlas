# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US6111703A/embodiment-9
- source: US6111703A
- example: Embodiment 9, in text.md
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
elements and one aspheric surface. The focal length is 100 mm at f/2.8.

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
| 1 | 33.856 | 8.38 | 1.72916 / 54.68 | element 1 |
| 2 | 73.806 | 3.81 | air |  |
| 3 | -259.811 | 2.79 | 1.6398 / 34.46 | element 2 |
| 4 | 40.204 | 5.9 | air |  |
| 5 | infinity | 1.43 | air | stop |
| 6 | 52.999 | 7.2 | 1.6398 / 34.46 | element 3 |
| 7 | 31.413 | 21.36 | 1.7432 / 49.34 | element 4 |
| 8 | -109.215 | 11.01 | air |  |
| 9 | -31.605 | 4.34 | 1.52542 / 55.78 | element 5 |
| 10 | -72.042 | 50.488593 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -1.234 | 2.55244E-06 | 1.4506E-09 | -2.20318E-13 | 6.03546E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
