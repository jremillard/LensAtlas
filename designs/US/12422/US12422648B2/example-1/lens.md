# Camera lens, 9 elements, 14.08 mm

- lens: US12422648B2/example-1
- source: US12422648B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.08
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 9
elements and 16 aspheric surfaces. The focal length is 14.08 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.144 | 1.5 | 1.5168 / 64.17 | element 1 |
| 2 | 9.096 | 5.171 | air |  |
| 3 | 87.775 | 1.7 | 1.5365 / 55.91 | element 2, asphere |
| 4 | 147.218 | 0.15 | air | asphere |
| 5 | 10.427 | 2.66 | 1.6397 / 23.53 | element 3, asphere |
| 6 | 8.188 | 1.852 | air | asphere |
| 7 | infinity | -0.056 | air | stop |
| 8 | 30.043 | 4.08 | 1.768 / 49.24 | element 4, asphere |
| 9 | -18.334 | 0.152 | air | asphere |
| 10 | 14.562 | 3.58 | 1.5365 / 55.91 | element 5, asphere |
| 11 | -27.131 | 0.15 | air | asphere |
| 12 | -148.371 | 1.33 | 1.6397 / 23.53 | element 6, asphere |
| 13 | 10.908 | 1.129 | air | asphere |
| 14 | 33.914 | 4.2 | 1.5365 / 55.91 | element 7, asphere |
| 15 | -17.089 | 1.648 | air | asphere |
| 16 | 17.452 | 2.1 | 1.5365 / 55.91 | element 8, asphere |
| 17 | 9.576 | 0.683 | air | asphere |
| 18 | 16.19 | 2.02 | 1.5365 / 55.91 | element 9, asphere |
| 19 | 11.111 | 1 | air | asphere |
| 20 | infinity | 1.1 | 1.5168 / 64.17 |  |
| 21 | infinity | 2.241 | air |  |
| 22 | infinity | 1.1 | 1.5168 / 64.17 |  |
| 23 | infinity | 0.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 6.96E-04 | -1.45E-05 | -7.19E-08 | 2.41E-09 | 0 | 0 |
| 4 | 0 | 1.37E-03 | -3.06E-05 | -2.89E-07 | 1.23E-08 | 0 | 0 |
| 5 | 0 | -2.86E-04 | -1.83E-06 | -4.46E-07 | 1.39E-08 | 0 | 0 |
| 6 | 0 | -1.28E-03 | 3.28E-05 | -1.29E-06 | 2.98E-08 | 0 | 0 |
| 8 | 0 | -2.55E-05 | 2.05E-06 | -3.2E-07 | 9.13E-09 | 0 | 0 |
| 9 | 0 | 1.07E-04 | -4.13E-06 | 1.05E-08 | 1.15E-09 | 0 | 0 |
| 10 | 0 | -8.78E-05 | -5.47E-06 | 1.02E-07 | 1.43E-09 | 0 | 0 |
| 11 | 0 | -7.14E-04 | 2.54E-05 | -6.82E-07 | 9.01E-09 | 0 | 0 |
| 12 | 0 | -5.18E-04 | 2.55E-05 | -7.99E-07 | 7.74E-09 | 0 | 0 |
| 13 | 0 | -3.85E-04 | 1.64E-05 | -3.33E-07 | 3.47E-10 | 0 | 0 |
| 14 | 0 | -2.56E-04 | 7.64E-06 | 3.44E-07 | -7.15E-09 | -1.73E-11 | 0 |
| 15 | 0 | -4.43E-04 | 2.37E-05 | -3.95E-07 | 7.38E-09 | -7.36E-11 | 0 |
| 16 | 0 | -1.65E-03 | 2.27E-05 | -8.49E-08 | -5.31E-09 | 6.12E-11 | 0 |
| 17 | 0 | -1.76E-03 | 2.01E-05 | -1.67E-07 | 4.64E-10 | -3.97E-13 | 0 |
| 18 | 0 | -1.92E-03 | 4.09E-05 | -4.03E-07 | 1.91E-09 | -4.52E-12 | 5.99E-15 |
| 19 | 0 | -1.95E-03 | 4.36E-05 | -6.9E-07 | 6.82E-09 | -3.78E-11 | 8.13E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.08 | mm | 0.0563 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -27.8256 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 401.1862 | mm | 3.21 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -111.1036 | mm | 0.889 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.389 | mm | 0.123 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.2085 | mm | 0.146 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.8324 | mm | 0.127 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 21.8072 | mm | 0.174 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -43.6109 | mm | 0.349 | printed | TABLE-US-00001 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -76.6626 | mm | 0.613 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 5.451 | mm | 0.0218 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 10.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
