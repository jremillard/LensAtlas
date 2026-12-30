# Zoom lens, 14 elements, 16.5 to 53.3 mm, f/3.6 to 5.9

- lens: US8259400B2/example-4
- source: US8259400B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 53.3
- f_number: 3.6 to 5.9
- half_field_deg: 42.3 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, and method
for manufacturing zoom lens system". It has 14 elements and one aspheric surface. The focal length
is 16.5 to 53.3 mm at f/3.6 to 5.9, with a half field of 42.3 to 14.9 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 3.6 | 42.3 | 29.65 | 1.69 | 11.08 | 38.562458 |
| 2 | 32.5 | 4.9 | 23.7 | 8.16 | 7.4 | 5.37 | 57.903971 |
| 3 | 53.3 | 5.9 | 14.9 | 0.69 | 11.23 | 1.54 | 84.724546 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.043 | 1.9 | 1.5168 / 64.12 | element 1 |
| 2 | 16.1 | 0.17 | 1.55389 / 38.09 | element 2 |
| 3 | 13.9 | 11 | air | asphere |
| 4 | -114.885 | 1.4 | 1.804 / 46.58 | element 3 |
| 5 | 30.106 | 3 | air |  |
| 6 | 120.351 | 1.28 | 1.804 / 46.58 | element 4 |
| 7 | 50.332 | 0.1 | air |  |
| 8 | 33.144 | 3.5 | 1.80518 / 25.43 | element 5 |
| 9 | 838.075 | d9 | air |  |
| 10 | 31.539 | 0.9 | 1.7552 / 27.51 | element 6 |
| 11 | 16.806 | 4.3 | 1.5168 / 64.12 | element 7 |
| 12 | -57.15 | 2.06 | air |  |
| 13 | 24.603 | 2.1 | 1.51823 / 58.89 | element 8 |
| 14 | 107.987 | d14 | air |  |
| 15 | infinity | 2.9 | air | stop |
| 16 | -50.1 | 2.75 | 1.85026 / 32.35 | element 9 |
| 17 | -14.65 | 0.8 | 1.7725 / 49.61 | element 10 |
| 18 | 104.52 | 2.5 | air |  |
| 19 | infinity | 1.2 | 1.5168 / 64.12 | element 11 |
| 20 | 100.452 | d20 | air |  |
| 21 | infinity | 2.75 | 1.48749 / 70.45 | element 12 |
| 22 | -24.078 | 0.1 | air |  |
| 23 | 74.578 | 4.72 | 1.49782 / 82.56 | element 13 |
| 24 | -16.452 | 1 | 1.801 / 34.96 | element 14 |
| 25 | -49.26 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1.0 | 2.4762E-05 | 5.9408E-08 | -7.241E-11 | 6.812E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.56 | mm | 0.154 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 42.3 deg, position 1 | 14.25 | mm | 0.285 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 32.5 | mm | 0.13 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.91 | mm | 0.232 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 53.3 | mm | 0.213 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 84.73 | mm | 0.339 | printed | lens table of Example 4 in text.md |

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
