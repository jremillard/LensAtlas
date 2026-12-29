# Camera lens, 8 elements, 24.7 mm, f/3.6

- lens: US5329402A/embodiment-4
- source: US5329402A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.7
- f_number: 3.6
- half_field_deg: 42.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide-angle zoom lens". It has 8 elements and one
aspheric surface. The focal length is 24.7 mm at f/3.6, with a half field of 42.3 degrees.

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
- Half field: 42.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.926 | 1.8 | 1.64 / 60 | element 1 |
| 2 | 19.426 | 4.35 | air |  |
| 3 | 40.099 | 2 | 1.713 / 53.9 | element 2, asphere |
| 4 | 19.352 | 11 | air |  |
| 5 | 27.036 | 2.65 | 1.80458 / 25.5 | element 3 |
| 6 | 37.267 | 21.5007 | air |  |
| 7 | 31.83 | 3 | 1.66755 / 42 | element 4 |
| 8 | -205.378 | 4.4 | air |  |
| 9 | 18.742 | 5 | 1.6228 / 57 | element 5 |
| 10 | -320.505 | 0.5 | air |  |
| 11 | -67.481 | 4.5 | 1.86074 / 23 | element 6 |
| 12 | 17.623 | 1 | air |  |
| 13 | 37.964 | 1.1 | 1.84042 / 43.3 | element 7 |
| 14 | 15.381 | 4.8 | 1.59507 / 35.5 | element 8 |
| 15 | -27.223 | 38.231257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.1243E-06 | 8.1922E-09 | 2.4302E-11 | 6.2192E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 15 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
