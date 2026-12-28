# Miniature camera lens, 5 elements, 2.6 mm, f/2.05

- lens: US10185125B2/embodiment-3
- source: US10185125B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.6
- f_number: 2.05
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.6 mm at f/2.05, with a half field of 44.9 degrees.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.247 | 0.368 | 1.545 / 56 | element 1, asphere |
| 2 | 3.009 | 0.075 | air | asphere |
| 3 | infinity | 0.221 | air | stop |
| 4 | -22.664 | 0.22 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.632 | 0.03 | air | asphere |
| 6 | -3.081 | 0.23 | 1.66 / 20.4 | element 3, asphere |
| 7 | 6.791 | 0.382 | air | asphere |
| 8 | -3.558 | 0.503 | 1.639 / 23.5 | element 4, asphere |
| 9 | -0.744 | 0.03 | air | asphere |
| 10 | 7.901 | 0.444 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.722 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.192 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.97877 | -8.3236E-02 | -6.8916E-02 | 1.8581E-03 | -9.8E-01 | 1.5029E+00 | -1.7428E+00 | 0 |
| 2 | -2.9395 | -6.8666E-03 | -3.3761E-01 | 9.2984E-01 | -3.3709E+00 | 3.3271E+00 | 0 | 0 |
| 4 | 16.261 | -1.4655E-01 | 1.1784E-01 | -3.2949E+00 | 8.8277E+00 | -1.7027E+01 | 1.1796E+01 | 0 |
| 5 | 1.1168 | -3.6058E-01 | 2.1985E+00 | -1.0132E+01 | 1.7367E+01 | -1.2532E+01 | 0 | 0 |
| 6 | 11.838 | -8.0985E-01 | 3.3605E+00 | -1.3211E+01 | 2.6903E+01 | -3.0107E+01 | 1.5736E+01 | 0 |
| 7 | -36.637 | -5.3261E-01 | 1.2973E+00 | -4.0096E+00 | 7.4993E+00 | -8.5163E+00 | 4.3917E+00 | 0 |
| 8 | -59.003 | -1.2049E-01 | 7.2004E-01 | -4.197E+00 | 1.0313E+01 | -1.3214E+01 | 8.3813E+00 | -2.0572E+00 |
| 9 | -5.8908 | -5.3586E-01 | 1.3673E+00 | -3.3208E+00 | 4.8338E+00 | -3.6215E+00 | 1.3314E+00 | -1.9214E-01 |
| 10 | -21.878 | -3.8829E-01 | -3.7077E-01 | 1.1465E+00 | -1.0126E+00 | 4.5113E-01 | -1.045E-01 | 1.0041E-02 |
| 11 | -5.8752 | -3.0292E-01 | 2.633E-01 | -1.6862E-01 | 7.2717E-02 | -2.0018E-02 | 3.1339E-03 | -2.1303E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.64 | mm | 0.0291 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.18 | mm | 0.0254 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.28 | mm | 0.0102 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
