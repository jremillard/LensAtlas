# Camera lens, 4 elements, 6.4 mm, f/5.6

- lens: US6717748B2/embodiment-2
- source: US6717748B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.4
- f_number: 5.6
- half_field_deg: 27.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Low-cost, single focus lens". It has
4 elements and 2 aspheric surfaces. The focal length is 6.4 mm at f/5.6, with a half field of 27.4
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
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5355 | 2.8 | 1.80518 / 25.5 | element 1 |
| 2 | 18.653 | 1.18 | air |  |
| 3 | 9.4426 | 0.79 | 1.71736 / 29.5 | element 2 |
| 4 | 1.9538 | 2.36 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 4.4042 | 4.3 | 1.58913 / 61.2 | element 3 |
| 7 | -4.166 | 0.24 | air |  |
| 8 | 9.212 | 1.4 | 1.50848 / 56.4 | element 4, asphere |
| 9 | 7.1098 | 4.13 | air | asphere |
| 10 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.002439 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -7.8158 | -6.5629E-03 | -1.8521E-03 | 0 | 0 |
| 9 | -5.8074 | -8.6045E-04 | -1.8578E-03 | 1.6695E-04 | -3.0849E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.4 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
