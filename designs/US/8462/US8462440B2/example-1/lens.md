# Wide-angle lens, 14 elements, 1 mm, f/2.9

- lens: US8462440B2/example-1
- source: US8462440B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.9
- half_field_deg: 56.72
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
having the same". It has 14 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.9,
with a half field of 56.72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.72 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.48 | 0.14 | 1.59282 / 68.6 | element 1 |
| 2 | 1.865 | 0.58 | air |  |
| 3 | 2.041 | 0.14 | 1.497 / 81.5 | element 2 |
| 4 | 1.436 | 0.92 | air |  |
| 5 | 2.369 | 0.14 | 1.43875 / 94.9 | element 3 |
| 6 | 0.752 | 0.77 | air | asphere |
| 7 | 4.71 | 0.35 | 1.92286 / 18.9 | element 4 |
| 8 | 1.54 | 0.45 | air |  |
| 9 | 3.352 | 0.35 | 1.91082 / 35.3 | element 5 |
| 10 | -7.811 | 0.28 | air |  |
| 11 | -84.07 | 0.14 | 1.801 / 35 | element 6 |
| 12 | 1.446 | 0.33 | 1.72047 / 34.7 | element 7 |
| 13 | -2.619 | 0.07 | air |  |
| 14 | -2.765 | 0.35 | 1.618 / 63.3 | element 8 |
| 15 | 0.749 | 0.4 | 1.65412 / 39.7 | element 9 |
| 16 | -2.906 | 0.51 | air |  |
| 17 | infinity | 0.04 | air | stop |
| 18 | 6.257 | 0.17 | 1.834 / 37.2 | element 10 |
| 19 | 1.5 | 0.03 | air |  |
| 20 | 1.25 | 0.4 | 1.497 / 81.5 | element 11 |
| 21 | -0.682 | 0.14 | 1.834 / 37.2 | element 12 |
| 22 | -52.074 | 0.01 | air |  |
| 23 | 5.967 | 0.36 | 1.497 / 81.5 | element 13 |
| 24 | -0.921 | 0.01 | air |  |
| 25 | -2.299 | 0.19 | 1.71736 / 29.5 | element 14, asphere |
| 26 | -1.883 | 2.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -0.669359 | -2.6E-02 | -3.48578E-02 | 6.37046E-03 | -5.45424E-02 |
| 25 | 5.4847 | -1.89495E-02 | 4.81412E-03 | -9.22734E-03 | -1.01663E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.82 | mm | 0.0113 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
