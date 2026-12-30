# Zoom lens, 10 elements, 45 mm, f/3.7

- lens: US6212018B1/table-3
- source: US6212018B1
- example: Table 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- f_number: 3.7
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kabushiki Kaisha from the patent "Zoom lens system". It has 10 elements
and one aspheric surface. The focal length is 45 mm at f/3.7, with a half field of 36.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.601 | 2 | 1.58939 / 64.3 | element 1 |
| 2 | 18.757 | 6.43 | air |  |
| 3 | 184.923 | 2.6 | 1.49 / 69.8 | element 2 |
| 4 | -740.971 | 2.19 | air |  |
| 5 | 46.445 | 2.9 | 1.57999 / 58.2 | element 3 |
| 6 | 96.021 | 6.36 | air |  |
| 7 | 19.788 | 3 | 1.66487 / 49.4 | element 4 |
| 8 | 26.141 | 9.02 | air |  |
| 9 | infinity | 1.5 | air | stop in the patent, stop |
| 10 | 33.215 | 3.44 | 1.51633 / 64.1 | 9 in the patent, element 5 |
| 11 | -31.886 | 1.4 | 1.80518 / 25.4 | 10 in the patent, element 6 |
| 12 | 700.056 | 1 | air | 11 in the patent |
| 13 | -312.703 | 2.2 | 1.73077 / 40.5 | 12 in the patent, element 7 |
| 14 | -31.528 | 14.29 | air | 13 in the patent, asphere |
| 15 | -108.171 | 3.8 | 1.62101 / 36 | 14 in the patent, element 8 |
| 16 | -24.16 | 1 | air | 15 in the patent |
| 17 | -36.266 | 1.6 | 1.78 / 51.9 | 16 in the patent, element 9 |
| 18 | -116.511 | 4.73 | air | 17 in the patent |
| 19 | -18.318 | 2 | 1.7725 / 49.6 | 18 in the patent, element 10 |
| 20 | -75.376 | 17.210466 | air | 19 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 1.489E-05 | 3.057E-08 | 1.462E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | lens table of Table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 17.22 | mm | 0.0689 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
