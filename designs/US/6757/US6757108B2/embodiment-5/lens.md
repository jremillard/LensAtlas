# Zoom lens, 11 elements, 29 mm, f/3.5

- lens: US6757108B2/embodiment-5
- source: US6757108B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29
- f_number: 3.5
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 11 elements and one
aspheric surface. The focal length is 29 mm at f/3.5, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.274 | 1.2 | 1.60311 / 60.7 | element 1 |
| 2 | 20.174 | 8.86 | air |  |
| 3 | 128.303 | 1.5 | 1.6779 / 55.3 | element 2 |
| 4 | 38.046 | 0.7 | air |  |
| 5 | 35.956 | 3.5 | 1.84666 / 23.8 | element 3 |
| 6 | 69.757 | 0.2 | air |  |
| 7 | 60.695 | 2 | 1.52538 / 56.3 | element 4 |
| 8 | 44.562 | 34.92 | air | asphere |
| 9 | 25.001 | 4.46 | 1.58913 / 61.2 | element 5 |
| 10 | -55.016 | 0.1 | air |  |
| 11 | 31.21 | 4.65 | 1.51742 / 52.4 | element 6 |
| 12 | -27.089 | 1 | 1.80518 / 25.4 | element 7 |
| 13 | 167.329 | 4.57 | air |  |
| 14 | -81.962 | 4.48 | 1.80518 / 25.4 | element 8 |
| 15 | -14 | 1 | 1.8061 / 40.9 | element 9 |
| 16 | 41.231 | 8.01 | air |  |
| 17 | -4585.308 | 3.37 | 1.7725 / 49.6 | element 10 |
| 18 | -20.293 | 1.15 | air |  |
| 19 | -15.095 | 1 | 1.80518 / 25.4 | element 11 |
| 20 | -24.749 | 36.712395 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -5.855E-06 | -2.0789E-09 | -2.7939E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29 | mm | 0.116 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 36.7 | mm | 0.147 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8, 13, 16 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
