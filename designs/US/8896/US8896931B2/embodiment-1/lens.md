# Miniature camera lens, 7 elements, 6.7 mm, f/3.58

- lens: US8896931B2/embodiment-1
- source: US8896931B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- f_number: 3.58
- half_field_deg: 31.24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus".
It has 7 elements and 13 aspheric surfaces. The focal length is 6.7 mm at f/3.58, with a half field
of 31.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.241 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -219.982 | 0.8 | 1.635 / 23.868 | element 1, asphere |
| 2 | 37.795 | 1.261 | air | asphere |
| 3 | 19.107 | 4.963 | 1.531 / 55.907 | element 2, asphere |
| 4 | -26.558 | 0.938 | air | asphere |
| 5 | -11.325 | 0.7 | 1.531 / 55.907 | element 3, asphere |
| 6 | 5.38 | 2.029 | air | asphere |
| 7 | 7.678 | 1.554 | 1.635 / 23.868 | element 4, asphere |
| 8 | 12.601 | 16.49 | air | asphere |
| 9 | 9.267 | 0.952 | 1.531 / 55.907 | element 5, asphere |
| 10 | 18.326 | 1 | air | asphere |
| 11 | infinity | 5.603 | air | stop |
| 12 | 7.099 | 3.3 | 1.497 / 81.558 | element 6, asphere |
| 13 | -12.474 | 0.801 | air | asphere |
| 14 | 11.525 | 0.55 | 1.635 / 23.868 | element 7, asphere |
| 15 | 5.469 | 8.35 | air |  |
| 16 | infinity | 0.38 | 1.552 / 63.423 |  |
| 17 | infinity | 1.84 | air |  |
| 18 | infinity | 0.5 | 1.517 / 64.197 |  |
| 19 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.44E-05 | 5.013E-07 | -2.225E-09 | 0 |
| 2 | 0 | 2.044E-06 | 5.85E-08 | 1.151E-09 | 0 |
| 3 | 0 | 2.979E-05 | -6.969E-07 | 1.838E-09 | 0 |
| 4 | 0 | 6.923E-05 | -5.377E-07 | 5.925E-10 | 0 |
| 5 | 0 | 5.618E-04 | -1.519E-06 | 0 | 0 |
| 6 | 0 | -7.828E-04 | 3.872E-05 | -1.26E-06 | 3.542E-08 |
| 7 | 0 | -1.555E-04 | 3.11E-05 | -3.74E-07 | 0 |
| 8 | 0 | 1.326E-04 | 2.375E-05 | -7.142E-07 | 0 |
| 9 | 0 | -4.383E-05 | -6.224E-06 | 8.5E-07 | -1.011E-07 |
| 10 | 0 | 7.456E-05 | 3.269E-06 | 0 | 0 |
| 12 | 0 | -6.613E-04 | -2.338E-05 | -4.589E-07 | 7.087E-08 |
| 13 | 0 | -1.079E-03 | 3.018E-05 | 0 | 0 |
| 14 | 0 | -1.24E-03 | 2.902E-05 | 6.1E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
