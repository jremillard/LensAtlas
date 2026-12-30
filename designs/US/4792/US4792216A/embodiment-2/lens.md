# Camera lens, 4 elements, 100 mm, f/2.88

- lens: US4792216A/embodiment-2
- source: US4792216A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.88
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Photographic lens system". It has
4 elements and one aspheric surface. The focal length is 100 mm at f/2.88, with a half field of 32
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
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.69 | 9.51 | 1.713 / 53.93 | element 1 |
| 2 | 110.57 | 2.4 | air |  |
| 3 | -168.71 | 3.61 | 1.80518 / 25.43 | element 2 |
| 4 | 78.75 | 8.97 | air |  |
| 5 | 120.47 | 5.59 | 1.805 / 40.97 | element 3 |
| 6 | -120.47 | 22.37 | air |  |
| 7 | -19.23 | 3.45 | 1.4914 / 57.82 | element 4 |
| 8 | -29.65 | 43.311546 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | 0 | 6.556E-07 | -2.026E-08 | 8.258E-11 | -2.415E-13 | 3.585E-16 | -2.596E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
