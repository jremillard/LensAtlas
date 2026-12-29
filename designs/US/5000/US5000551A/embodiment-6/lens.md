# Camera lens, 13 elements, 36.03 mm, f/3.6

- lens: US5000551A/embodiment-6
- source: US5000551A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.03
- f_number: 3.6
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 13 elements and one aspheric
surface. The focal length is 36.03 mm at f/3.6, with a half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.343 | 1.5 | 1.86074 / 23 | element 1 |
| 2 | 58.652 | 7.3 | 1.5186 / 69.9 | element 2 |
| 3 | -122.366 | 0.1 | air |  |
| 4 | 33.396 | 3.8 | 1.6968 / 55.6 | element 3 |
| 5 | 52.877 | 1.79 | air |  |
| 6 | 85.328 | 1.5 | 1.67025 / 57.5 | element 4 |
| 7 | 13.626 | 5.1 | air |  |
| 8 | -24.265 | 2.4 | 1.80458 / 25.5 | element 5, asphere |
| 9 | -13.985 | 1.2 | 1.78797 / 47.5 | element 6 |
| 10 | -1196.567 | 0.2 | air |  |
| 11 | 31.517 | 2.3 | 1.80458 / 25.5 | element 7 |
| 12 | 70.772 | 14.26 | air |  |
| 13 | 47.033 | 3.5 | 1.5168 / 64.1 | element 8 |
| 14 | -38.87 | 0.1 | air |  |
| 15 | 20.876 | 6.2 | 1.50137 / 56.4 | element 9 |
| 16 | -21.57 | 3 | 1.80384 / 33.9 | element 10 |
| 17 | 59.933 | 9.11 | air |  |
| 18 | 356.27 | 4.5 | 1.6172 / 54 | element 11 |
| 19 | -22.902 | 0.1 | air |  |
| 20 | 78.513 | 3.3 | 1.6516 / 58.5 | element 12 |
| 21 | -56.099 | 2.4 | air |  |
| 22 | -19.489 | 1.2 | 1.79631 / 40.9 | element 13 |
| 23 | -387.656 | 41.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -3.808E-06 | -1.145E-07 | 1.538E-09 | -1.336E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.03 | mm | 0.144 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 41.4128 | mm | 0.166 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
