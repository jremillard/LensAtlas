# Camera lens, 13 elements, 36.03 mm, f/3.6

- lens: US5000551A/embodiment-8
- source: US5000551A
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 36.03
- f_number: 3.6
- half_field_deg: 32.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens". It has 13 elements and one aspheric
surface. The focal length is 36.03 mm at f/3.6, with a half field of 32.35 degrees.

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
| 1 | 113.125 | 1.5 | 1.86074 / 23 | element 1 |
| 2 | 57.134 | 7.3 | 1.5186 / 69.9 | element 2 |
| 3 | -126.031 | 0.1 | air |  |
| 4 | 33.04 | 3.8 | 1.6516 / 58.5 | element 3 |
| 5 | 54.293 | 1.33 | air |  |
| 6 | 52.18 | 1.5 | 1.67025 / 57.5 | element 4, asphere |
| 7 | 12.713 | 5.1 | air |  |
| 8 | -24.918 | 1.1 | 1.7481 / 52.3 | element 5 |
| 9 | 32.898 | 2.3 | 1.86074 / 23 | element 6 |
| 10 | 167.263 | 0.1 | air |  |
| 11 | 27.406 | 1.9 | 1.80458 / 25.5 | element 7 |
| 12 | 52.45 | 15.02 | air |  |
| 13 | 51.155 | 3.5 | 1.5186 / 69.9 | element 8 |
| 14 | -38.045 | 0.1 | air |  |
| 15 | 20.881 | 6.2 | 1.50137 / 56.4 | element 9 |
| 16 | -21.302 | 3 | 1.80384 / 33.9 | element 10 |
| 17 | 64.699 | 8.89 | air |  |
| 18 | -7924.511 | 4.5 | 1.65844 / 50.8 | element 11 |
| 19 | -23.176 | 0.1 | air |  |
| 20 | 78.513 | 3.3 | 1.6228 / 57 | element 12 |
| 21 | -51.82 | 2.4 | air |  |
| 22 | -19.489 | 1.2 | 1.79631 / 40.9 | element 13 |
| 23 | -325.859 | 41.74 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -3.724E-06 | -6.826E-08 | 4.312E-10 | -1.677E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 36.03 | mm | 0.144 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 41.7425 | mm | 0.167 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
