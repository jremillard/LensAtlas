# Wide-angle lens, 12 elements, 20.442 mm, f/2.86

- lens: US4957355A/embodiment-9
- source: US4957355A
- example: Embodiment 9, in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 20.442
- f_number: 2.86
- half_field_deg: 47
- magnification: -0.092
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikor Corp. from the patent "Retrofocus type lens system". It has 12 elements
and one aspheric surface. The focal length is 20.442 mm at f/2.86, with a half field of 47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 211.316 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.838 | 5.5 | 1.49782 / 82.6 | element 1 |
| 2 | 98.286 | 0.1 | air |  |
| 3 | 20.435 | 1 | 1.79504 / 28.6 | element 2 |
| 4 | 10.557 | 4.5 | air |  |
| 5 | 23.243 | 1 | 1.77279 / 49.4 | element 3 |
| 6 | 9.546 | 3.8 | air |  |
| 7 | 192.347 | 1 | 1.7481 / 52.3 | element 4 |
| 8 | 9.754 | 8 | 1.6727 / 32.2 | element 5 |
| 9 | -54.36 | 0.1 | air |  |
| 10 | 40.298 | 3.5 | 1.69911 / 27.8 | element 6 |
| 11 | 224.269 | 1.1 | air |  |
| 12 | -30.795 | 3.5 | 1.59507 / 35.5 | element 7 |
| 13 | -16.084 | 2.3 | air |  |
| 14 | -86.714 | 3.75 | 1.78797 / 47.5 | element 8 |
| 15 | -18.905 | 1.2 | 1.7847 / 26.1 | element 9 |
| 16 | 63.203 | 0.6 | air |  |
| 17 | -782.958 | 2.5 | 1.50137 / 56.3 | element 10 |
| 18 | -18.19 | 3.5 | air |  |
| 19 | -88.061 | 4 | 1.62041 / 60.1 | element 11, asphere |
| 20 | -16.625 | 1 | air |  |
| 21 | -15.481 | 1.6 | 1.73046 / 25.5 | element 12 |
| 22 | -22.97 | 39.7623 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | -1.043E-05 | 3.801E-08 | -6.003E-10 | 1.742E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.442 | mm | 0.0818 | printed | lens table of Embodiment 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.886 | mm | 0.152 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.092, like the distance of the
  image.
- The space after surface 18 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
