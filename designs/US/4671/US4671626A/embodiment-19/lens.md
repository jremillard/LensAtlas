# Camera lens, 5 elements, 100 mm, f/1.7

- lens: US4671626A/embodiment-19
- source: US4671626A
- example: Embodiment 19, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.7
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
5 elements and one aspheric surface. The focal length is 100 mm at f/1.7, with a half field of 23
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.495 | 9.78 | 1.807 / 39.71 | element 1 |
| 2 | 216.539 | 0.31 | air |  |
| 3 | 39.728 | 7.57 | 1.7885 / 45.68 | element 2 |
| 4 | 54.019 | 3.69 | air |  |
| 5 | 112.069 | 2 | 1.75 / 25.14 | element 3 |
| 6 | 24.968 | 21.38 | air |  |
| 7 | -26.647 | 5.18 | 1.5916 / 30.9 | element 4, asphere |
| 8 | -37.419 | 0.43 | air |  |
| 9 | 4271.335 | 12 | 1.618 / 63.45 | element 5 |
| 10 | -37.616 | 72.90604 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -2.9249295E-07 | -2.2255527E-08 | 8.3421913E-11 | -1.2940707E-13 | -6.5806102E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
