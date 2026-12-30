# Miniature camera lens, 6 elements, 3.19 mm, f/2.08

- lens: US8830594B1/embodiment-12
- source: US8830594B1
- example: Embodiment 12, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 2.08
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.19 mm at f/2.08, with a half field of
42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.124 | air | stop |
| 2 | 2.028 | 0.43 | 1.535 / 56.3 | element 1, asphere |
| 3 | 5.513 | 0.159 | air | asphere |
| 4 | 2.267 | 0.229 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.269 | 0.275 | air | asphere |
| 6 | -38.129 | 0.55 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.673 | 0.172 | air | asphere |
| 8 | -0.692 | 0.423 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.439 | 0.025 | air | asphere |
| 10 | 2.292 | 0.489 | 1.544 / 55.9 | element 5, asphere |
| 11 | 7.929 | 0.025 | air | asphere |
| 12 | 1.154 | 0.574 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.051 | 0.8 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.409 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.75282 | -1.729E-02 | -8.1298E-02 | 3.997E-01 | -1.2375E+00 | 1.6808E+00 | -9.8323E-01 | 0 |
| 3 | -20.266 | -1.1678E-01 | -3.8638E-03 | -4.1518E-02 | -2.2334E-01 | 3.1945E-01 | -3.0678E-01 | 0 |
| 4 | -1.4295 | -2.1131E-01 | -4.1998E-01 | 1.562E+00 | -3.7418E+00 | 4.1684E+00 | -2.1307E+00 | 0 |
| 5 | -5.0078 | -7.997E-02 | -2.2816E-01 | 4.3095E-01 | -5.4127E-01 | 3.066E-01 | -1.0915E-01 | 0 |
| 6 | 10 | -6.7619E-02 | 1.4085E-01 | -5.2968E-01 | 7.4268E-01 | -5.5056E-01 | 1.7098E-01 | 0 |
| 7 | -3.0416 | -1.3223E-01 | 5.0888E-02 | 5.1927E-02 | -1.8926E-01 | 1.0973E-01 | -1.616E-03 | 0 |
| 8 | -1.5331 | 1.4144E-01 | -1.9907E-01 | 4.3076E-01 | -4.5144E-01 | 2.602E-01 | -6.9377E-02 | 0 |
| 9 | -1.148 | -6.0456E-02 | 1.4E-01 | -1.1823E-01 | 1.1052E-01 | -5.0159E-02 | 7.8723E-03 | 0 |
| 10 | -9.2657 | 8.9876E-02 | -1.3674E-01 | 6.1483E-02 | -1.2113E-02 | -1.8553E-03 | 1.4956E-03 | -2.15E-04 |
| 11 | -1 | 1.845E-01 | -2.2824E-01 | 1.1742E-01 | -3.6076E-02 | 6.5477E-03 | -5.9362E-04 | 1.6693E-05 |
| 12 | -3.4524 | -1.9078E-01 | 6.7653E-02 | -1.0832E-02 | 8.5468E-04 | -3.8704E-05 | 2.724E-06 | -2.0499E-07 |
| 13 | -3.3537 | -1.2898E-01 | 5.5422E-02 | -1.472E-02 | 2.4683E-03 | -2.5749E-04 | 1.5433E-05 | -4.1247E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0128 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
