# Zoom lens, 5 elements, 39.18 mm, f/4

- lens: US5434711A/example-7
- source: US5434711A
- example: Example 7, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.18
- f_number: 4
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 4 aspheric surfaces. The focal length is 39.18 mm at f/4, with a half field of 30.1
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
- Half field: 30.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -164.79 | 1.5 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 127.435 | 2.02 | air |  |
| 3 | 16.572 | 3.82 | 1.48749 / 70.2 | element 2 |
| 4 | 65.131 | 4.02 | air |  |
| 5 | -23.371 | 1.5 | 1.80518 / 25.4 | element 3, asphere |
| 6 | -39.403 | 5.5 | 1.62374 / 47.1 | element 4 |
| 7 | -12.264 | 18.98 | air | asphere |
| 8 | -14.566 | 1.5 | 1.72916 / 54.7 | element 5 |
| 9 | -76.186 | 9.686264 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.70412E-06 | -1.97002E-08 | 9.09167E-11 |
| 5 | 0 | -1.51371E-04 | -3.76409E-07 | -3.27915E-08 |
| 7 | 0 | -3.63448E-05 | -3.00621E-07 | -7.83003E-12 |
| 9 | 0 | -3.36075E-05 | 6.663E-08 | -2.98331E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.18 | mm | 0.157 | printed | lens table of Example 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.67 | mm | 0.0387 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 7 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
