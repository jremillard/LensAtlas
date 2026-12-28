# Miniature camera lens, 5 elements, 3.9 mm, f/2.08

- lens: US10429616B2/example-7
- source: US10429616B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.08
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.9 mm at f/2.08, with a half field of 39.4 degrees.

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
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2625 | air | stop |
| 2 | 1.56011 | 0.60767 | 1.544 / 55.86 | element 1, asphere |
| 3 | 23 | 0.023 | air | asphere |
| 4 | 8.66769 | 0.231 | 1.65 / 21.54 | element 2, asphere |
| 5 | 2.65209 | 0.36318 | air | asphere |
| 6 | 28.68485 | 0.46491 | 1.535 / 55.66 | element 3, asphere |
| 7 | -200 | 0.45545 | air | asphere |
| 8 | -25.61059 | 0.63763 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.33366 | 0.33421 | air | asphere |
| 10 | -2.871 | 0.487 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.8269 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.33527 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.240003E-02 | -6.741343E-02 | 1.144991E-01 | -8.427047E-02 | 0 | 0 | 0 |
| 3 | 0 | -1.966224E-01 | 6.943538E-01 | -9.039921E-01 | 3.539739E-01 | 0 | 0 | 0 |
| 4 | 0 | -2.029026E-01 | 7.947761E-01 | -9.609671E-01 | 3.586809E-01 | 2.269166E-02 | 0 | 0 |
| 5 | 0 | -3.010548E-02 | 2.030602E-01 | -8.507994E-02 | -5.984523E-02 | 7.97197E-02 | 0 | 0 |
| 6 | 0 | -1.418695E-01 | -3.543066E-03 | 9.911403E-02 | -2.228508E-01 | 1.788701E-01 | 0 | 0 |
| 7 | 0 | -1.128456E-01 | -4.604748E-02 | 8.652979E-02 | -1.135003E-01 | 5.826743E-02 | 0 | 0 |
| 8 | 0 | -1.786706E-02 | -6.741885E-02 | 1.122724E-01 | -1.467424E-01 | 9.823444E-02 | -3.37092E-02 | 4.827133E-03 |
| 9 | -7.402589 | -1.880924E-01 | 2.488454E-01 | -2.333981E-01 | 1.481235E-01 | -5.422236E-02 | 1.020253E-02 | -7.684518E-04 |
| 10 | 0 | -1.113766E-01 | 5.245606E-02 | 1.131143E-03 | -3.907493E-03 | 7.177689E-04 | -3.534959E-05 | -8.121016E-07 |
| 11 | -13.53587 | -7.10374E-02 | 2.397357E-02 | -4.915606E-03 | 3.508867E-04 | 2.894085E-05 | -5.958222E-06 | 2.718917E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.4 deg | 3.26 | mm | 0.0652 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
