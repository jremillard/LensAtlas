# Camera lens, 5 elements, 100 mm, f/1.73

- lens: US4671626A/embodiment-4
- source: US4671626A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.73
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
5 elements and one aspheric surface. The focal length is 100 mm at f/1.73, with a half field of 23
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
| 1 | 43.94 | 10.6 | 1.713 / 53.93 | element 1 |
| 2 | 149.478 | 0.31 | air |  |
| 3 | 50.409 | 7.2 | 1.5916 / 30.9 | element 2, asphere |
| 4 | 28.529 | 27.46 | air |  |
| 5 | -30.454 | 3.5 | 1.75 / 25.14 | element 3 |
| 6 | -580.252 | 2.6 | air |  |
| 7 | -98.629 | 5.7 | 1.834 / 37.05 | element 4 |
| 8 | -44.344 | 0.31 | air |  |
| 9 | 456.704 | 7.8 | 1.7885 / 45.68 | element 5 |
| 10 | -58.342 | 71.5412 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -5.3758636E-07 | 5.7219712E-11 | -5.3440595E-13 | 2.5120249E-16 | 1.0606701E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
