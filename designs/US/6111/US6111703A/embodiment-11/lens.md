# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US6111703A/embodiment-11
- source: US6111703A
- example: Embodiment 11, in text.md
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
| 1 | 38.715 | 8.07 | 1.72916 / 54.68 | element 1 |
| 2 | 77.173 | 6.31 | air |  |
| 3 | -147.929 | 3.13 | 1.76182 / 26.52 | element 2 |
| 4 | 140.314 | 4.04 | air |  |
| 5 | infinity | 3.88 | air | stop |
| 6 | 86.204 | 7.02 | 1.62588 / 35.7 | element 3 |
| 7 | 32.623 | 19.31 | 1.7859 / 44.2 | element 4 |
| 8 | -136.837 | 13.8 | air | asphere |
| 9 | -25.648 | 3.51 | 1.52542 / 55.78 | element 5 |
| 10 | -53.35 | 45.329262 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -3.589 | -2.67104E-07 | -1.20449E-09 | 2.95698E-12 | -1.09006E-14 |
| 10 | 0.583 | 3.16274E-06 | 1.74665E-09 | -6.97917E-13 | 2.83112E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
