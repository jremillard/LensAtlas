# Camera lens, 5 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-29
- source: US4787721A
- example: Embodiment 29, in text.md
- type: camera lens
- elements: 5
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
5 elements and one aspheric surface. The focal length is 100 mm at f/1.9, with a half field of 32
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
| 1 | 48.015 | 10.5 | 1.7885 / 45.68 | element 1 |
| 2 | 259.8 | 2.8 | air |  |
| 3 | -272.61 | 3.19 | 1.80518 / 25.43 | element 2 |
| 4 | 65.039 | 7 | air |  |
| 5 | -476.98 | 5.01 | 1.4914 / 57.82 | element 3, asphere |
| 6 | -601.862 | 9.22 | air |  |
| 7 | 281.103 | 13.01 | 1.67 / 57.07 | element 4 |
| 8 | -50.624 | 37.5 | air |  |
| 9 | -58.947 | 7.5 | 1.58144 / 40.89 | element 5 |
| 10 | 1055.43 | 27.128099 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -4.0044E-06 | -1.2788E-09 | -3.627E-13 | -1.6887E-15 | 2.2283E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is told once for the whole invention: about 64 degrees.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
