# Zoom lens, 8 elements, 29 mm, f/3.3

- lens: US6757108B2/embodiment-1
- source: US6757108B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 29
- f_number: 3.3
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 8 elements and one
aspheric surface. The focal length is 29 mm at f/3.3, with a half field of 38.2 degrees.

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
| 1 | 50.964 | 1.2 | 1.72342 / 38 | element 1 |
| 2 | 19.092 | 5.48 | air |  |
| 3 | 39.411 | 1 | 1.60311 / 60.7 | element 2 |
| 4 | 20.339 | 4.15 | air |  |
| 5 | 32.831 | 4.11 | 1.78472 / 25.7 | element 3 |
| 6 | 100.706 | 0.2 | air |  |
| 7 | 91.6 | 1.8 | 1.52538 / 56.3 | element 4 |
| 8 | 52.697 | 31.97 | air | asphere |
| 9 | 30.488 | 2.98 | 1.62299 / 58.2 | element 5 |
| 10 | -1378.414 | 0.1 | air |  |
| 11 | 19.895 | 3.33 | 1.56883 / 56.3 | element 6 |
| 12 | 76.761 | 2.81 | air |  |
| 13 | -153.487 | 5.58 | 1.71736 / 29.5 | element 7 |
| 14 | 15.603 | 1.15 | air |  |
| 15 | 29.769 | 5 | 1.51742 / 52.4 | element 8 |
| 16 | -36.095 | 43.957955 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | -1.6147E-05 | -2.6675E-08 | 1.3573E-11 | -3.2468E-13 | 1.8136E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 29 | mm | 0.116 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 43.97 | mm | 0.176 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
