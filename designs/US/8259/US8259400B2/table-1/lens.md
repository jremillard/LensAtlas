# Zoom lens, 12 elements, 16.5 to 53.3 mm, f/3.5 to 6

- lens: US8259400B2/table-1
- source: US8259400B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 53.3
- f_number: 3.5 to 6
- half_field_deg: 42.2 to 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, and method
for manufacturing zoom lens system". It has 12 elements and one aspheric surface. The focal length
is 16.5 to 53.3 mm at f/3.5 to 6, with a half field of 42.2 to 14.95 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 3.5 | 42.2 | 31.23 | 1.61 | 15.53 | 38.292609 |
| 2 | 32.8 | 4.8 | 23.6 | 9.55 | 7.22 | 9.92 | 57.782185 |
| 3 | 53.3 | 6 | 14.95 | 2.07 | 11.15 | 5.99 | 84.336386 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.333 | 1.9 | 1.795 / 45.3 | element 1 |
| 2 | 16.1 | 0.17 | 1.55389 / 38.09 | element 2 |
| 3 | 13.6 | 10.6 | air | asphere |
| 4 | -102.031 | 1.5 | 1.72916 / 54.66 | element 3 |
| 5 | 27.621 | 2.3 | air |  |
| 6 | 28.541 | 3.45 | 1.84666 / 23.78 | element 4 |
| 7 | 82.554 | d7 | air |  |
| 8 | 27.3 | 0.9 | 1.80518 / 25.43 | element 5 |
| 9 | 15.551 | 4.6 | 1.51823 / 58.89 | element 6 |
| 10 | -37.422 | 0.1 | air |  |
| 11 | 25.246 | 2.45 | 1.51823 / 58.89 | element 7 |
| 12 | 55.309 | d12 | air |  |
| 13 | infinity | 2.9 | air | stop |
| 14 | -32.302 | 2.75 | 1.85026 / 32.35 | element 8 |
| 15 | -11.682 | 0.8 | 1.7725 / 49.61 | element 9 |
| 16 | 161.664 | d16 | air |  |
| 17 | infinity | 3 | 1.51823 / 58.89 | element 10 |
| 18 | -23.681 | 0.1 | air |  |
| 19 | 114.651 | 5 | 1.49782 / 82.56 | element 11 |
| 20 | -16.345 | 1 | 1.85026 / 32.35 | element 12 |
| 21 | -46.453 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.0 | 2.5491E-05 | 5.9408E-08 | -1.065E-10 | 7.2775E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.29 | mm | 0.153 | printed | lens table of Table 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.2 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 32.8 | mm | 0.131 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.79 | mm | 0.231 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 53.3 | mm | 0.213 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 84.31 | mm | 0.337 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 for the conical coefficient of surface 3, which would be a sphere by its own
  formula. With a sphere the lens is far from sharp at every position, even on the axis; with a
  parabola (conical coefficient 0, K = -1) it is sharp over the whole field at every position, and
  the image height at the printed field is right. The parabola is used here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
