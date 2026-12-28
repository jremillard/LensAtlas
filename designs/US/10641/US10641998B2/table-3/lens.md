# Wide-angle lens, 6 elements, 1.791 mm, f/2.44

- lens: US10641998B2/table-3
- source: US10641998B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.791
- f_number: 2.44
- half_field_deg: 59.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 1.791 mm at f/2.44, with a half
field of 59.8 degrees.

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
- Half field: 59.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.56901 | 0.321 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 4.58916 | 0.225 | air | asphere |
| 3 | -6.5634 | 0.312 | 1.5439 / 55.95 | element 2, asphere |
| 4 | -3.79022 | 0 | air | asphere |
| 5 | infinity | 0.053 | air | stop in the patent, stop |
| 6 | -15.5557 | 0.403 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -2.36527 | 0.067 | air | 6 in the patent, asphere |
| 8 | 2.38548 | 0.236 | 1.6614 / 20.41 | 7 in the patent, element 4, asphere |
| 9 | 2.14829 | 0.102 | air | 8 in the patent, asphere |
| 10 | -8.29789 | 1.129 | 1.5439 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -0.62158 | 0.061 | air | 10 in the patent, asphere |
| 12 | 1.36992 | 0.357 | 1.6355 / 23.97 | 11 in the patent, element 6, asphere |
| 13 | 0.49638 | 0.54 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.352 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 150 | 2.4149E-01 | -1.1741E-01 | -2.2654E-02 | 1.2681E-01 | -2.3265E-01 | 1.8629E-01 | -6.5753E-02 |
| 2 | 20.625 | 3.4068E-01 | 2.1682E-01 | -2.1374E+00 | 4.8259E+00 | -7.5422E+00 | 2.9895E+00 | 2.458E+00 |
| 3 | -24.9 | 3.1838E-02 | -1.4676E-01 | -3.0706E-02 | 3.2422E-01 | 1.7595E+00 | 2.4323E+00 | -1.5642E+01 |
| 4 | -60.722 | 3.5649E-02 | 2.0343E-01 | -7.3755E-01 | 7.5005E+00 | 9.4921E+01 | 3.5506E+02 | -4.7229E+03 |
| 6 | 0 | -3.0462E-03 | -6.8119E-01 | 1.1322E+00 | 3.2503E+00 | -2.6269E+01 | -9.184E+01 | 9.5053E+02 |
| 7 | 6.7855 | -1.2887E+00 | 4.4848E+00 | -1.529E+01 | 2.9185E+01 | -2.288E+01 | 2.1935E-01 | -1.425E+01 |
| 8 | 5.1938 | -1.498E+00 | 3.5628E+00 | -1.0655E+01 | 2.0556E+01 | -1.7588E+01 | 4.8203E+00 | -1.4252E+00 |
| 9 | -17.415 | -1.2689E-01 | -5.8253E-01 | 2.4926E+00 | -5.2313E+00 | 5.1041E+00 | -1.7596E+00 | -6.3753E-03 |
| 10 | 41.374 | 2.9563E-01 | -6.9171E-01 | 1.8418E+00 | -3.5193E+00 | 3.3105E+00 | -1.196E+00 | -8.232E-03 |
| 11 | -2 | 1.8648E-01 | -9.8736E-01 | 1.8638E+00 | -2.1039E+00 | 1.3602E+00 | -3.7344E-01 | 3.5981E-03 |
| 12 | -22.713 | -3.1371E-02 | -6.7103E-01 | 1.1639E+00 | -1.0954E+00 | 5.3907E-01 | -1.32E-01 | 1.4095E-02 |
| 13 | -3.7937 | -2.2556E-01 | 1.3988E-01 | -4.0814E-02 | -1.1552E-02 | 1.2331E-02 | -3.5216E-03 | 3.5939E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.791 | mm | 0.00716 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.683 | mm | 0.0775 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.864 | mm | 0.127 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.074 | mm | 0.0406 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -54.096 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.175 | mm | 0.0094 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.456 | mm | 0.0116 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.8 deg | 2.285 | mm | 0.0457 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, number of surfaces.
