# Camera lens, 13 elements, 18.388 mm

- lens: US4957355A/embodiment-5
- source: US4957355A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 18.388
- f_number: not given
- half_field_deg: not given
- magnification: -0.084
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 13 elements and
one aspheric surface. The focal length is 18.388 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 201.896 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.468 | 1.5 | 1.79668 / 45.4 | element 1 |
| 2 | 25.408 | 4.5 | air |  |
| 3 | 36.586 | 7 | 1.6516 / 58.5 | element 2 |
| 4 | 307.778 | 0.1 | air |  |
| 5 | 21.467 | 1 | 1.79668 / 45.4 | element 3 |
| 6 | 13.177 | 3.9 | air |  |
| 7 | 26.377 | 1 | 1.62041 / 60.1 | element 4 |
| 8 | 13.648 | 2.5 | air |  |
| 9 | 39.31 | 1 | 1.62041 / 60.1 | element 5 |
| 10 | 10.376 | 4.5 | 1.59507 / 35.5 | element 6 |
| 11 | 13.044 | 1.2 | air |  |
| 12 | 28.874 | 11 | 1.69911 / 27.8 | element 7 |
| 13 | -21.448 | 2.35 | air |  |
| 14 | -26.846 | 4.5 | 1.64831 / 33.7 | element 8 |
| 15 | -14.715 | 1.2 | 1.86074 / 23 | element 9 |
| 16 | 94.602 | 0.4 | air |  |
| 17 | 77.278 | 3.4 | 1.66755 / 42 | element 10 |
| 18 | -14.604 | 3.466 | air |  |
| 19 | -26.377 | 1.5 | 1.49108 / 57.6 | element 11 |
| 20 | -24.967 | 0.7 | air | asphere |
| 21 | -23.894 | 5.3 | 1.59319 / 67.9 | element 12 |
| 22 | -12.15 | 1.4 | 1.86074 / 23 | element 13 |
| 23 | -15.154 | 39.3359 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | 6.101E-05 | 2.141E-07 | -1.112E-09 | 4.037E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.388 | mm | 0.0736 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.791 | mm | 0.151 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.084, like the distance of the
  image.
- The space after surface 18 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
