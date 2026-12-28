# Miniature camera lens, 6 elements, 3.91 mm, f/1.7

- lens: US10663695B2/example-3
- source: US10663695B2
- example: Example 3, TABLE-US-00003 in text.md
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
| 1 | infinity | -0.4148 | air | stop |
| 2 | 1.6175 | 0.7137 | 1.544 / 55.86 | element 1, asphere |
| 3 | 5.7426 | 0.0252 | air | asphere |
| 4 | 5.1349 | 0.21 | 1.661 / 20.37 | element 2, asphere |
| 5 | 4.2356 | 0.5015 | air | asphere |
| 6 | -14.9483 | 0.4384 | 1.661 / 20.37 | element 3, asphere |
| 7 | 72.0036 | 0.0504 | air | asphere |
| 8 | -4.7552 | 0.9477 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.4215 | 0.02 | air | asphere |
| 10 | 4.77 | 0.3658 | 1.614 / 25.58 | element 5, asphere |
| 11 | 2.64 | 0.2782 | air | asphere |
| 12 | 3.0573 | 0.3993 | 1.535 / 55.66 | element 6, asphere |
| 13 | 1.2552 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4232 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.67583E-02 | -9.131112E-02 | 2.972311E-01 | -5.459363E-01 | 5.51933E-01 | -2.927886E-01 | 6.020633E-02 |
| 3 | 0 | -3.075204E-01 | 6.868693E-01 | -1.091956E+00 | 1.23289E+00 | -9.653794E-01 | 4.459986E-01 | -8.829163E-02 |
| 4 | 0 | -3.110407E-01 | 7.592557E-01 | -1.266736E+00 | 1.639565E+00 | -1.480384E+00 | 7.938588E-01 | -1.784782E-01 |
| 5 | 0 | -4.184615E-02 | 1.000237E-01 | -7.685139E-02 | 1.504258E-01 | -3.44605E-01 | 3.763308E-01 | -1.507638E-01 |
| 6 | 0 | -1.74496E-01 | 4.125112E-01 | -2.028268E+00 | 5.004237E+00 | -7.110474E+00 | 5.324747E+00 | -1.640728E+00 |
| 7 | 0 | -1.955987E-01 | 3.715015E-01 | -5.593222E-01 | 4.026639E-01 | -1.033344E-01 | -2.033619E-02 | 1.290651E-02 |
| 8 | 0 | -1.637552E-01 | 5.865762E-01 | -9.429588E-01 | 8.842064E-01 | -4.704424E-01 | 1.31037E-01 | -1.497701E-02 |
| 9 | -5.119861 | -7.038125E-02 | -4.426055E-02 | 9.965855E-02 | -6.154976E-02 | 2.456451E-02 | -6.155751E-03 | 6.450635E-04 |
| 10 | -1 | 9.5466E-02 | -3.013795E-01 | 2.517653E-01 | -1.18544E-01 | 2.731154E-02 | -1.963429E-03 | -1.128505E-04 |
| 11 | -1 | 5.588236E-03 | -1.675713E-01 | 1.360497E-01 | -6.134956E-02 | 1.631496E-02 | -2.343932E-03 | 1.393502E-04 |
| 12 | 0 | -4.164567E-01 | 2.42215E-01 | -7.382361E-02 | 1.338864E-02 | -1.462763E-03 | 8.938939E-05 | -2.368584E-06 |
| 13 | -6.492679 | -1.97702E-01 | 1.105875E-01 | -3.312239E-02 | 5.821833E-03 | -6.040631E-04 | 3.465772E-05 | -8.599661E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.0 deg | 3.24 | mm | 0.0648 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
