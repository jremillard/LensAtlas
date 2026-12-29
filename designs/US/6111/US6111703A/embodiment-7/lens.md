# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US6111703A/embodiment-7
- source: US6111703A
- example: Embodiment 7, in text.md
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
| 1 | 38.649 | 7.69 | 1.7725 / 49.6 | element 1 |
| 2 | 72.769 | 4.04 | air |  |
| 3 | -273.191 | 3.46 | 1.64769 / 33.79 | element 2 |
| 4 | 51.791 | 5.35 | air |  |
| 5 | infinity | 2.61 | air | stop |
| 6 | 67.419 | 4.82 | 1.57501 / 41.5 | element 3 |
| 7 | 24.666 | 21.27 | 1.741 / 52.64 | element 4 |
| 8 | -225.559 | 14.48 | air |  |
| 9 | -25.224 | 3.57 | 1.52542 / 55.78 | element 5, asphere |
| 10 | -34.874 | 53.18859 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0.062 | -6.591E-06 | 1.10455E-08 | -1.72908E-12 | 7.11982E-15 |
| 10 | -0.098 | -3.14929E-06 | 1.21401E-08 | -3.09824E-12 | 6.64411E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
