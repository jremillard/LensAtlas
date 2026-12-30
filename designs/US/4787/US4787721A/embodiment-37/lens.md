# Camera lens, 6 elements, 100 mm, f/1.9

- lens: US4787721A/embodiment-37
- source: US4787721A
- example: Embodiment 37, in text.md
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
| 1 | 40.38 | 11.58 | 1.713 / 53.93 | element 1 |
| 2 | 78.722 | 7.38 | air |  |
| 3 | -110.97 | 4.49 | 1.84666 / 23.83 | element 2 |
| 4 | 221.875 | 8.06 | air |  |
| 5 | 58.648 | 11.03 | 1.6968 / 56.47 | element 3 |
| 6 | -100.196 | 0.5 | air |  |
| 7 | -880.033 | 5.03 | 1.4914 / 57.82 | element 4, asphere |
| 8 | 392.977 | 25.55 | air |  |
| 9 | -27.741 | 3.83 | 1.53241 / 51.54 | element 5 |
| 10 | -125.821 | 0.5 | air |  |
| 11 | -315.433 | 7.05 | 1.7725 / 49.77 | element 6 |
| 12 | -109.32 | 26.852468 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -3.0345E-06 | -6.5228E-11 | 2.2421E-12 | -2.5095E-15 | -6.7241E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 37 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is told once for the whole invention: about 64 degrees.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
