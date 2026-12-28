# Wide-angle lens, 5 elements, 1.88 mm, f/2.3

- lens: US10942338B2/example-4
- source: US10942338B2
- example: Example 4, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.88
- f_number: 2.3
- half_field_deg: 55.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 1.88 mm at f/2.3, with a half field of 55.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50000 | 0.2555 | 1.535 / 55.66 | element 1, asphere |
| 2 | 4.6208 | 0.4811 | air | asphere |
| 3 | infinity | 0.0628 | air | stop |
| 4 | infinity | 0.6118 | 1.544 / 55.86 | element 2, asphere |
| 5 | -1.2083 | 0.0601 | air | asphere |
| 6 | 3.4176 | 0.2358 | 1.661 / 20.37 | element 3, asphere |
| 7 | 1.9098 | 0.2433 | air | asphere |
| 8 | -3.3031 | 0.8361 | 1.535 / 55.66 | element 4, asphere |
| 9 | -0.6476 | 0.1588 | air | asphere |
| 10 | 2.6555 | 0.4123 | 1.661 / 20.37 | element 5, asphere |
| 11 | 0.6868 | 0.2922 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.5853 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.105095E-01 | -3.187898E-01 | 2.378319E-01 | -5.814225E-02 | -6.401283E-02 | 2.631158E-02 | 0 |
| 2 | 0 | 5.550665E-01 | 2.514082E-01 | -2.793401E+00 | 8.409688E+00 | -1.189825E+01 | 6.288743E+00 | 0 |
| 4 | 0 | -1.256969E-01 | -2.902973E-01 | 3.398346E-01 | -4.694887E+00 | -1.75514E-11 | 0 | 0 |
| 5 | 0 | -2.957236E-02 | -4.219707E-01 | 1.964177E+00 | -7.461296E+00 | 1.335492E+01 | -1.773782E+01 | 9.567404E+00 |
| 6 | 0 | -2.474477E-01 | -1.49028E-01 | 9.4958E-01 | -2.478092E+00 | 2.869132E+00 | -1.633924E+00 | 0 |
| 7 | 0 | -2.200098E-01 | 4.994203E-02 | 1.06488E-03 | -9.378248E-02 | 2.592505E-02 | -9.325692E-03 | 0 |
| 8 | 0 | 2.039792E-01 | -3.182333E-02 | -2.125742E-02 | -1.39153E-03 | -2.756319E-03 | 8.895767E-03 | -1.483016E-03 |
| 9 | -2.963167 | -1.339758E-01 | 5.358069E-02 | 3.189312E-02 | 2.380943E-02 | -7.877977E-04 | -3.040199E-03 | -2.301546E-03 |
| 10 | 0 | -2.204477E-01 | -1.380856E-03 | 8.931776E-03 | -4.71327E-03 | -1.93103E-03 | 6.091021E-04 | 3.932583E-04 |
| 11 | -5.21734 | -1.048087E-01 | 2.886538E-02 | -4.442541E-03 | -4.914906E-04 | 1.372065E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.88 | mm | 0.00752 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 55.4 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
