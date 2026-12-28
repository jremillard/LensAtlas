# Miniature camera lens, 6 elements, 3.91 mm, f/1.7

- lens: US10663695B2/example-4
- source: US10663695B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 1.7
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.91 mm at f/1.7, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.33 | air | stop |
| 2 | 1.636 | 0.7606 | 1.544 / 55.86 | element 1, asphere |
| 3 | 6.7713 | 0.025 | air | asphere |
| 4 | 5.3935 | 0.21 | 1.661 / 20.37 | element 2, asphere |
| 5 | 3.7807 | 0.4354 | air | asphere |
| 6 | -42.5885 | 0.4772 | 1.661 / 20.37 | element 3, asphere |
| 7 | 129.059 | 0.0587 | air | asphere |
| 8 | -4.0201 | 0.9046 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.3487 | 0.02 | air | asphere |
| 10 | 4.5977 | 0.35 | 1.614 / 25.58 | element 5, asphere |
| 11 | 2.2123 | 0.3249 | air | asphere |
| 12 | 2.8962 | 0.39 | 1.535 / 55.66 | element 6, asphere |
| 13 | 1.2921 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4163 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.314854E-02 | -5.682942E-02 | 1.668851E-01 | -2.76891E-01 | 2.53355E-01 | -1.210188E-01 | 2.075327E-02 |
| 3 | 0 | -3.613569E-01 | 9.936721E-01 | -1.719659E+00 | 1.936687E+00 | -1.431532E+00 | 6.183792E-01 | -1.159321E-01 |
| 4 | 0 | -3.794969E-01 | 1.061752E+00 | -1.787632E+00 | 2.023345E+00 | -1.497351E+00 | 6.517456E-01 | -1.166212E-01 |
| 5 | 0 | -6.410773E-02 | 6.27226E-02 | 4.529589E-01 | -1.589295E+00 | 2.427362E+00 | -1.837758E+00 | 5.702602E-01 |
| 6 | 0 | -1.534905E-01 | 1.877188E-01 | -8.541968E-01 | 1.720304E+00 | -2.069428E+00 | 1.281047E+00 | -3.099234E-01 |
| 7 | 0 | -2.125438E-01 | 4.551382E-01 | -7.959582E-01 | 7.045416E-01 | -2.88478E-01 | 2.111336E-02 | 1.435418E-02 |
| 8 | 0 | -1.864116E-01 | 7.268569E-01 | -1.330793E+00 | 1.427642E+00 | -8.730578E-01 | 2.810034E-01 | -3.692293E-02 |
| 9 | -5.181441 | -9.314452E-02 | 7.195772E-03 | 3.639762E-02 | -2.514733E-02 | 1.758129E-02 | -7.665171E-03 | 1.18004E-03 |
| 10 | -1 | 4.740399E-02 | -2.529879E-01 | 2.237765E-01 | -1.255168E-01 | 4.510762E-02 | -1.041374E-02 | 1.181161E-03 |
| 11 | -1 | -6.428117E-02 | -7.909205E-02 | 7.115787E-02 | -3.013285E-02 | 7.182004E-03 | -9.062191E-04 | 4.703129E-05 |
| 12 | 0 | -3.972425E-01 | 2.148717E-01 | -6.237913E-02 | 1.10373E-02 | -1.210867E-03 | 7.666617E-05 | -2.182116E-06 |
| 13 | -6.33031 | -1.925412E-01 | 1.003552E-01 | -3.115335E-02 | 5.97858E-03 | -7.004774E-04 | 4.682143E-05 | -1.390026E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.24 | mm | 0.0648 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
