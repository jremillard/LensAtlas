# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-34
- source: US4787721A
- example: Embodiment 34, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
6 elements and one aspheric surface. The focal length is 100 mm at f/1.9, with a half field of 32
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
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.748 | 11 | 1.6228 / 56.98 | element 1 |
| 2 | 74.308 | 3.89 | air |  |
| 3 | 202.519 | 4.37 | 1.4914 / 57.82 | element 2, asphere |
| 4 | 333.61 | 4.11 | air |  |
| 5 | -105.626 | 4.39 | 1.84666 / 23.83 | element 3 |
| 6 | 143.485 | 6.24 | air |  |
| 7 | 96.032 | 12.92 | 1.7885 / 45.68 | element 4 |
| 8 | -78.295 | 12.6 | air |  |
| 9 | 486.563 | 6.04 | 1.6935 / 51.83 | element 5 |
| 10 | -98.063 | 10.08 | air |  |
| 11 | -37.286 | 4.53 | 1.51763 / 53.47 | element 6 |
| 12 | 335.398 | 41.650045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.4311E-06 | 1.7824E-09 | -8.8274E-12 | 1.307E-14 | -7.4044E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 34 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is told once for the whole invention: about 64 degrees.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
