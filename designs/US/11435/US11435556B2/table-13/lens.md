# Miniature camera lens, 6 elements, 6.444 mm, f/2.6

- lens: US11435556B2/table-13
- source: US11435556B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.444
- f_number: 2.6
- half_field_deg: 22.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 6.444 mm at f/2.6, with a half field of
22.55 degrees.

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
- Half field: 22.555 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.587 | air | stop in the patent, stop |
| 2 | 1.444 | 0.635 | 1.5264 / 76.86 | 1 in the patent, element 1, asphere |
| 3 | 2.657 | 0.054 | air | 2 in the patent, asphere |
| 4 | 2.974 | 0.501 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | 42.181 | 0.119 | air | 4 in the patent, asphere |
| 6 | -21.008 | 0.23 | 1.661 / 20.53 | 5 in the patent, element 3, asphere |
| 7 | 5.049 | 0.183 | air | 6 in the patent, asphere |
| 8 | 4.071 | 0.23 | 1.5444 / 55.82 | 7 in the patent, element 4, asphere |
| 9 | 1.999 | 1.199 | air | 8 in the patent, asphere |
| 10 | -13.184 | 0.384 | 1.661 / 20.53 | 9 in the patent, element 5, asphere |
| 11 | -7.012 | 0.91 | air | 10 in the patent, asphere |
| 12 | -3.064 | 0.523 | 1.5346 / 55.69 | 11 in the patent, element 6, asphere |
| 13 | -11.923 | 0.392 | air | 12 in the patent, asphere |
| 14 | infinity | 0.2 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.125 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.58735 | -1.5951E-02 | 6.4758E-02 | -8.7183E-02 | 5.971E-02 | -7.7619E-03 | -3.4104E-03 | -7.9388E-04 |
| 3 | -52.936 | -1.8752E-01 | 2.701E-01 | -8.0383E-03 | 5.7828E-02 | -1.6346E-02 | -1.0757E-01 | 4.902E-02 |
| 4 | -83.033 | -1.6198E-01 | 2.1493E-01 | 2.4395E-01 | -1.6458E-01 | -1.2721E-01 | 1.1959E-01 | -2.9456E-02 |
| 5 | 88.973 | -2.0238E-02 | 1.5785E-01 | -1.7113E-01 | -8.4836E-02 | 1.9489E-01 | -5.0174E-02 | -2.0048E-02 |
| 6 | -995 | 6.2389E-02 | -1.4119E-01 | 1.6484E-01 | 1.8893E-01 | -6.2864E-01 | 6.4765E-01 | -2.5149E-01 |
| 7 | -460 | 3.1586E-01 | -1.1649E+00 | 2.6461E+00 | -1.1127E+00 | -5.1329E+00 | 9.9085E+00 | -5.4617E+00 |
| 8 | 18.948 | -3.411E-01 | -4.4705E-02 | 1.1232E+00 | -2.6819E+00 | 3.2308E+00 | -1.6878E+00 | -1.1472E-01 |
| 9 | -18.355 | 4.2511E-02 | -1.2228E-01 | 2.1305E-01 | 2.1502E-01 | -9.5578E-01 | 8.8608E-01 | -2.7433E-01 |
| 10 | -90.001 | -6.999E-02 | -3.0235E-02 | 3.0813E-02 | -1.6014E-02 | -2.1742E-03 | 4.7677E-03 | -9.0683E-04 |
| 11 | 16.295 | -6.0434E-02 | -4.7513E-03 | 1.7077E-03 | 3.5338E-03 | -3.7098E-03 | 1.0362E-03 | 2.5211E-05 |
| 12 | -0.17823 | -9.8986E-02 | 5.7568E-02 | -1.0346E-02 | -4.8599E-04 | 4.0287E-04 | -3.8937E-05 | 4.8772E-07 |
| 13 | -555.28 | -1.6739E-01 | 7.8183E-02 | -1.7154E-02 | 7.6111E-04 | 4.3973E-04 | -9.6817E-05 | 6.5975E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.444 | mm | 0.0258 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.555 deg | 2.629 | mm | 0.0526 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
