# Zoom lens, 9 elements, 18.5 mm, f/3.5

- lens: US7253966B2/table-2
- source: US7253966B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.5
- f_number: 3.5
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 9 elements and one
aspheric surface. The focal length is 18.5 mm at f/3.5, with a half field of 38.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 38.83 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 444.292 | 3.06 | 1.69895 / 30.1 | element 1 |
| 2 | -444.292 | 0.1 | air |  |
| 3 | 42.708 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 15.736 | 8.17 | air |  |
| 5 | 3776.523 | 1 | 1.6968 / 55.5 | element 3 |
| 6 | 22.22 | 1.84 | air |  |
| 7 | 31.745 | 5.22 | 1.6668 / 33 | element 4 |
| 8 | -140.405 | 0.2 | air |  |
| 9 | 64.463 | 1.9 | 1.52538 / 56.3 | element 5 |
| 10 | 62.546 | 39.43 | air | asphere |
| 11 | 54.135 | 2.49 | 1.58913 / 61.2 | element 6 |
| 12 | -87.008 | 0.1 | air |  |
| 13 | 18.098 | 3.4 | 1.51633 / 64.1 | element 7 |
| 14 | 304.893 | 3.19 | air |  |
| 15 | -48.503 | 5.9 | 1.6727 / 32.1 | element 8 |
| 16 | 17.164 | 1.15 | air |  |
| 17 | 37.978 | 5.3 | 1.51742 / 52.4 | element 9 |
| 18 | -22.94 | 37.652297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -2.0822E-05 | 1.9203E-08 | -9.4078E-10 | 5.60152E-12 | -1.3718E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.5 | mm | 0.074 | printed | lens table of Table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.63 | mm | 0.151 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
