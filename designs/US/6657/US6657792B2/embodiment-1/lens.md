# Zoom lens, 8 elements, 39.28 mm, f/5.8

- lens: US6657792B2/embodiment-1
- source: US6657792B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.28
- f_number: 5.8
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 39.28 mm at f/5.8, with a half field of 28.1 degrees.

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
- Half field: 28.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -24.738 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | -41.865 | 0.1 | air |  |
| 3 | 42.018 | 3 | 1.618 / 63.4 | element 2 |
| 4 | -51.984 | 2.5 | air |  |
| 5 | -30.566 | 1 | 1.883 / 40.8 | element 3 |
| 6 | 11.699 | 2.8 | 1.84666 / 23.8 | element 4 |
| 7 | 76.261 | 4 | air |  |
| 8 | 13.347 | 1.2 | 1.84666 / 23.8 | element 5 |
| 9 | 8.79 | 5.92 | 1.58636 / 60.9 | element 6 |
| 10 | -24.896 | 14.31 | air | asphere |
| 11 | 42.658 | 2.9 | 1.58547 / 29.9 | element 7, asphere |
| 12 | -218.83 | 5.05 | air | asphere |
| 13 | -9.753 | 1.5 | 1.72916 / 54.7 | element 8 |
| 14 | -508.814 | 9.429235 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 6.4024E-05 | -2.6444E-07 | 0 |
| 11 | 0 | 4.424E-05 | -6.3486E-07 | 1.1841E-08 |
| 12 | 0 | -5.9001E-05 | -3.062E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.28 | mm | 0.157 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 9.44 | mm | 0.0378 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
