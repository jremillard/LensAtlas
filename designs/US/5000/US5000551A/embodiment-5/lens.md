# Camera lens, 13 elements, 36 mm, f/3.6

- lens: US5000551A/embodiment-5
- source: US5000551A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36
- f_number: 3.6
- half_field_deg: 32.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 13 elements and one aspheric
surface. The focal length is 36 mm at f/3.6, with a half field of 32.35 degrees.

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
- Half field: 32.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.343 | 1.5 | 1.86074 / 23 | element 1 |
| 2 | 58.652 | 7.3 | 1.5186 / 69.9 | element 2 |
| 3 | -122.366 | 0.1 | air |  |
| 4 | 33.634 | 3.8 | 1.7335 / 51.1 | element 3 |
| 5 | 51.679 | 1.55 | air |  |
| 6 | 51.492 | 1.5 | 1.7481 / 52.3 | element 4, asphere |
| 7 | 13.662 | 5.1 | air |  |
| 8 | -24.72 | 2.8 | 1.80458 / 25.5 | element 5 |
| 9 | -14.348 | 1.2 | 1.77279 / 49.4 | element 6 |
| 10 | 418.286 | 0.2 | air |  |
| 11 | 30.648 | 1.9 | 1.80458 / 25.5 | element 7 |
| 12 | 64.282 | 14.33 | air |  |
| 13 | 48.21 | 3.5 | 1.5168 / 64.1 | element 8 |
| 14 | -37.593 | 0.1 | air |  |
| 15 | 21.267 | 6.2 | 1.50137 / 56.4 | element 9 |
| 16 | -21.285 | 3 | 1.80384 / 33.9 | element 10 |
| 17 | 62.757 | 9.63 | air |  |
| 18 | 340.249 | 4.5 | 1.713 / 53.9 | element 11 |
| 19 | -23.909 | 0.1 | air |  |
| 20 | 91.716 | 3.3 | 1.6516 / 58.5 | element 12 |
| 21 | -72.874 | 2.4 | air |  |
| 22 | -19.349 | 1.2 | 1.79631 / 40.9 | element 13 |
| 23 | -285.532 | 41.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.616E-06 | -8.343E-08 | 6.9071E-10 | -2.864E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36 | mm | 0.144 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 41.2 | mm | 0.165 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
