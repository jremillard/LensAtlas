# Zoom lens, 14 elements, 1 to 4.69 mm, f/2.47 to 3.22

- lens: US6931207B2/example-2
- source: US6931207B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 4.69
- f_number: 2.47 to 3.22
- half_field_deg: 37.05 to 9.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera having the same".
It has 14 elements and 2 aspheric surfaces. The focal length is 1 to 4.69 mm at f/2.47 to 3.22, with
a half field of 37.05 to 9.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.47 | 37.05 | 0.13 | 2.69 | 0.43 | 0.8535934 |
| 2 | 1.82 | not given | not given | 1.42 | 1.52 | 1.3 | 0.7744686 |
| 3 | 4.69 | 3.22 | 9.15 | 3.4 | 0.35 | 2.33 | 0.714206 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.891 | 0.24 | 1.84666 / 23.9 | element 1 |
| 2 | 4.867 | 0.81 | 1.48749 / 70.2 | element 2 |
| 3 | 63.56 | 0.03 | air |  |
| 4 | 5.039 | 0.53 | 1.696797 / 55.5 | element 3 |
| 5 | 18.362 | d5 | air |  |
| 6 | 6.932 | 0.15 | 1.772499 / 49.6 | element 4 |
| 7 | 1.319 | 0.6 | air |  |
| 8 | -6.059 | 0.12 | 1.743997 / 44.8 | element 5 |
| 9 | 2.47 | 0.27 | air |  |
| 10 | 3.727 | 0.4 | 1.84666 / 23.9 | element 6, asphere |
| 11 | -6.832 | 0.09 | air |  |
| 12 | -2.684 | 0.11 | 1.48749 / 70.2 | element 7 |
| 13 | -13.218 | d13 | air |  |
| 14 | infinity | 0.11 | air | stop |
| 15 | 1.369 | 0.54 | 1.8061 / 40.7 | element 8, asphere |
| 16 | -5.163 | 0.32 | 1.701536 / 41.2 | element 9 |
| 17 | 1.247 | 0.19 | air |  |
| 18 | 12.634 | 0.11 | 1.84666 / 23.9 | element 10 |
| 19 | 1.113 | 0.54 | 1.701536 / 41.2 | element 11 |
| 20 | -4.872 | 0.51 | air |  |
| 21 | 2.516 | 0.47 | 1.43875 / 95 | element 12 |
| 22 | -5.733 | d22 | air |  |
| 23 | 3.02 | 0.43 | 1.696797 / 55.5 | element 13 |
| 24 | -8.912 | 0.12 | 1.84666 / 23.8 | element 14 |
| 25 | 17.38 | 0.27 | air |  |
| 26 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 10.6605 | -9.0439E-03 | -2.33522E-02 | 2.08204E-02 | -2.7031E-02 |
| 15 | -0.460017 | -6.96826E-03 | 7.14048E-03 | -1.2914E-02 | 1.39686E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.82 | mm | 0.00728 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 4.69 | mm | 0.0188 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
