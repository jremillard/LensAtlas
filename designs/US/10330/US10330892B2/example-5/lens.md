# Miniature camera lens, 8 elements, 9.76 mm, f/1.4

- lens: US10330892B2/example-5
- source: US10330892B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.76
- f_number: 1.4
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 8 elements and
16 aspheric surfaces. The focal length is 9.76 mm at f/1.4, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.085 | 1.383 | 1.5443 / 55.86 | element 1, asphere |
| 2 | -22.067 | 0.046 | air | asphere |
| 3 | 52.315 | 0.976 | 1.5348 / 55.66 | element 2, asphere |
| 4 | -45.642 | 0.083 | air | asphere |
| 5 | infinity | 0.168 | air | stop |
| 6 | 4.997 | 0.702 | 1.6503 / 21.54 | element 3, asphere |
| 7 | 3.241 | 1.115 | air | asphere |
| 8 | 33.871 | 1.819 | 1.5348 / 55.66 | element 4, asphere |
| 9 | -11.326 | 0.197 | air | asphere |
| 10 | 20.175 | 0.847 | 1.5348 / 55.66 | element 5, asphere |
| 11 | 11.042 | 0.966 | air | asphere |
| 12 | -32.105 | 1.387 | 1.5443 / 55.86 | element 6, asphere |
| 13 | -4.516 | 0.03 | air | asphere |
| 14 | 28.241 | 1.677 | 1.6142 / 25.58 | element 7, asphere |
| 15 | 9.216 | 1.05 | air | asphere |
| 16 | 16.578 | 0.976 | 1.5348 / 55.66 | element 8, asphere |
| 17 | 4.241 | 0.55 | air | asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.619 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -4.135E-04 | -5.549E-05 | 4.888E-06 | -1.265E-07 | 0 | 0 | 0 |
| 2 | 0 | 5.471E-04 | 6.748E-05 | -3.587E-06 | 2.83E-08 | 0 | 0 | 0 |
| 3 | 0 | 1.066E-03 | 3.489E-05 | 3.711E-06 | -3.416E-07 | 0 | 0 | 0 |
| 4 | 0 | -1.202E-04 | 1.116E-04 | -5.746E-06 | -2.968E-08 | 0 | 0 | 0 |
| 6 | -0.1696 | -1.085E-02 | 1.028E-03 | -8.211E-05 | 3.033E-06 | -4.838E-08 | 0 | 0 |
| 7 | -0.2347 | -1.476E-02 | 1.177E-03 | -1.192E-04 | 5.844E-06 | -1.957E-07 | 0 | 0 |
| 8 | 0 | 2.274E-04 | -2.336E-04 | 2.42E-05 | -2.312E-06 | 0 | 0 | 0 |
| 9 | 0 | -2.481E-03 | -9.496E-05 | 1.87E-06 | -3.985E-07 | 0 | 0 | 0 |
| 10 | 0 | -6.384E-03 | -1.112E-04 | 6.306E-06 | 0 | 0 | 0 | 0 |
| 11 | 0 | -4.574E-03 | -3.509E-05 | -4.989E-06 | 0 | 0 | 0 | 0 |
| 12 | 0 | -8.538E-04 | 2.978E-04 | -3.947E-05 | 1.143E-06 | 0 | 0 | 0 |
| 13 | -1.537 | -3.218E-04 | 1.867E-04 | -2.354E-05 | 9.332E-07 | 0 | 0 | 0 |
| 14 | 0 | -2.096E-03 | 4.652E-05 | -4.117E-05 | 4.988E-06 | -2.694E-07 | 5.378E-09 | 0 |
| 15 | 0 | -1.428E-03 | -3.814E-04 | 3.678E-05 | -1.893E-06 | 5.84E-08 | -9.962E-10 | 7.125E-12 |
| 16 | 0 | -1.018E-02 | 2.357E-04 | 1.539E-05 | -8.96E-07 | 1.713E-08 | -1.163E-10 | 0 |
| 17 | -5.064 | -6.167E-03 | 2.863E-04 | -1.01E-05 | 2.53E-07 | -3.572E-09 | 2.053E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.76 | mm | 0.039 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.1 | mm | 0.129 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -47.13 | mm | 0.377 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.49 | mm | 0.0759 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -23.04 | mm | 0.184 | printed | TABLE-US-00005 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -10.96 | mm | 0.0877 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.0 deg | 7 | mm | 0.14 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
