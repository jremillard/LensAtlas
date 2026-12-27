# Miniature camera lens, 5 elements, 5.61 mm

- lens: US8269878B2/example-8
- source: US8269878B2
- example: Example 8, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.61
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus and mobile terminal". It has 5 elements and 9 aspheric surfaces. The focal length
is 5.61 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop |
| 2 | 2.626 | 0.91 | 1.6935 / 53.2 | element 1 |
| 3 | 31.43 | 0.1 | air | asphere |
| 4 | 5.86 | 0.4 | 1.632 / 23.4 | element 2, asphere |
| 5 | 2.534 | 0.78 | air | asphere |
| 6 | -8.265 | 0.5 | 1.632 / 23.4 | element 3, asphere |
| 7 | -12.646 | 0.35 | air | asphere |
| 8 | -49.423 | 1.46 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.777 | 0.45 | air | asphere |
| 10 | -9.688 | 0.5 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 2.176 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.701182 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 24.933 | -2.326E-03 | 1.7948E-03 | -2.8039E-04 | -3.844E-04 | -3.6371E-04 | 1.5315E-04 | -2.3132E-05 |
| 4 | 8.6801 | -2.8104E-02 | 1.7251E-02 | -7.6766E-03 | 2.7746E-03 | -1.1333E-03 | 7.6469E-05 | 0 |
| 5 | -3.6516 | 5.9919E-03 | 1.8297E-02 | -8.759E-03 | 6.7621E-03 | -1.4959E-03 | -1.845E-04 | 0 |
| 6 | 24.844 | -3.2566E-02 | 2.6232E-04 | 5.7545E-03 | 5.3935E-04 | 7.3479E-04 | -2.9141E-04 | 0 |
| 7 | 18.273 | -2.924E-02 | 4.9183E-03 | 9.1335E-04 | 5.8095E-04 | 8.0029E-05 | -5.5161E-05 | 0 |
| 8 | 25 | -1.3819E-03 | 1.3979E-03 | 1.8682E-04 | -6.0174E-05 | -9.0736E-07 | 4.5223E-07 | 0 |
| 9 | -5.6352 | -3.165E-02 | 1.3922E-02 | -2.864E-03 | 3.2907E-04 | -1.3209E-05 | -4.5117E-07 | 0 |
| 10 | 5.3311 | -4.1119E-02 | 9.6922E-03 | -5.3135E-04 | -1.9677E-04 | 3.7983E-05 | -1.9656E-06 | 0 |
| 11 | -11.151 | -3.2603E-02 | 6.2546E-03 | -9.3502E-04 | 8.3336E-05 | -4.5432E-06 | 1.1774E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.61 | mm | 0.0224 | printed | TABLE-US-00015 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.7 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
