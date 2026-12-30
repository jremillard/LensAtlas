# Miniature camera lens, 5 elements, 3.88 mm, f/2.43

- lens: US8736978B2/embodiment-2
- source: US8736978B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.43
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Single focus optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.88 mm at
f/2.43, with a half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.257 | air | stop |
| 2 | 1.325 | 0.44 | 1.53 / 55.8 | element 1, asphere |
| 3 | 4.035 | 0.15 | air | asphere |
| 4 | 3.547 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.088 | 0.351 | air | asphere |
| 6 | -14.711 | 0.341 | 1.53 / 55.8 | element 3, asphere |
| 7 | -2.38 | 0.336 | air | asphere |
| 8 | -0.775 | 0.32 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.014 | 0.137 | air | asphere |
| 10 | 1.798 | 0.75 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.451 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.727 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.090618 | -5.477E-03 | 6.2562E-02 | -1.0468E-01 | -4.4982E-03 | 2.1804E-01 | -2.2589E-01 | 0 |
| 3 | -18.994 | -1.0611E-01 | 9.4004E-02 | -3.682E-02 | -3.5998E-02 | 1.4877E-02 | -5.3215E-02 | 3.7245E-03 |
| 4 | -54.931 | -1.9305E-01 | 2.0225E-01 | 1.1215E-01 | -1.7022E-01 | -1.0814E-01 | 1.5134E-01 | 8.5009E-04 |
| 5 | -5.8532 | -1.5639E-01 | 3.9267E-01 | -1.2422E-01 | 5.9702E-02 | 2.5292E-03 | 3.9534E-02 | -3.2607E-04 |
| 6 | 20 | -1.4372E-01 | -1.814E-01 | 7.4513E-01 | -1.8383E+00 | 2.8644E+00 | -1.9346E+00 | 3.7936E-01 |
| 7 | 2.0929 | -4.7035E-02 | -4.6313E-02 | 6.814E-02 | 9.0268E-02 | -6.2663E-03 | -2.8534E-02 | 0 |
| 8 | -3.6177 | -1.4908E-01 | 4.5271E-02 | 1.7914E-01 | -9.3441E-02 | -1.7135E-02 | 2.876E-03 | 3.7245E-03 |
| 9 | -0.76011 | 1.0879E-01 | -3.49E-02 | 3.4395E-02 | 1.7041E-02 | -5.1615E-03 | -5.8079E-03 | 8.5009E-04 |
| 10 | -14.084 | -2.2137E-01 | 1.5633E-01 | -1.2221E-01 | 7.6115E-02 | -2.6469E-02 | 4.6455E-03 | -3.2607E-04 |
| 11 | -7.5737 | -1.0162E-01 | 4.8426E-02 | -2.2633E-02 | 7.8348E-03 | -1.748E-03 | 2.2427E-04 | -1.2325E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
