# Miniature camera lens, 8 elements, 9.22 mm, f/2.04

- lens: US11579412B2/embodiment-3
- source: US11579412B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.22
- f_number: 2.04
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 8 elements and 16 aspheric surfaces. The focal
length is 9.22 mm at f/2.04, with a half field of 40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.953 | air | stop |
| 2 | 3.099 | 1.021 | 1.545 / 56.1 | element 1, asphere |
| 3 | 9.755 | 0.04 | air | asphere |
| 4 | 8.883 | 0.34 | 1.669 / 19.5 | element 2, asphere |
| 5 | 4.794 | 0.71 | air | asphere |
| 6 | infinity | -0.353 | air |  |
| 7 | 5.191 | 0.44 | 1.544 / 56 | element 3, asphere |
| 8 | 6.998 | 0.372 | air | asphere |
| 9 | infinity | 0.366 | air |  |
| 10 | 61.843 | 0.418 | 1.669 / 19.5 | element 4, asphere |
| 11 | 25.325 | 0.109 | air | asphere |
| 12 | -159.622 | 0.429 | 1.544 / 56 | element 5, asphere |
| 13 | -15.17 | 0.97 | air | asphere |
| 14 | -15.795 | 0.47 | 1.639 / 23.5 | element 6, asphere |
| 15 | 9961.205 | 0.228 | air | asphere |
| 16 | 4.223 | 0.696 | 1.584 / 28.2 | element 7, asphere |
| 17 | 9.246 | -1.188 | air | asphere |
| 18 | infinity | 2.891 | air |  |
| 19 | -5.906 | 0.72 | 1.534 / 55.9 | element 8, asphere |
| 20 | 13.793 | 0.5 | air | asphere |
| 21 | infinity | 0.21 | 1.517 / 64.2 |  |
| 22 | infinity | 0.589 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.13284 | 6.1051E-04 | 2.1216E-04 | -2.0701E-04 | 1.1297E-04 | -3.5139E-05 | 5.3866E-06 | -3.4313E-07 |
| 3 | -43.09 | 8.9546E-03 | -3.76E-03 | 7.7532E-04 | 4.6691E-05 | -4.1132E-05 | 5.5584E-06 | -2.5745E-07 |
| 4 | -3.9469 | 4.759E-03 | -1.2099E-03 | 3.0634E-04 | 8.3915E-05 | -2.1726E-05 | -2.0597E-07 | 2.1143E-07 |
| 5 | 0.0039851 | 9.8948E-04 | 2.291E-03 | -4.4951E-04 | 1.6498E-04 | -1.8506E-05 | 1.9411E-06 | -4.5331E-07 |
| 7 | -12.895 | 4.2904E-03 | -8.0094E-04 | 5.0803E-04 | -1.1788E-04 | 8.4528E-05 | -4.1139E-05 | 1.4595E-05 |
| 8 | -1.0795 | -5.276E-03 | 1.5579E-04 | 1.3132E-03 | -1.6913E-03 | 1.3413E-03 | -6.2385E-04 | 1.7354E-04 |
| 10 | -90 | -1.4553E-02 | 2.8718E-03 | -4.6939E-03 | 3.5416E-03 | -1.7959E-03 | 5.8491E-04 | -1.1855E-04 |
| 11 | -90 | -1.6765E-02 | 2.6421E-03 | -3.2677E-03 | 1.9332E-03 | -7.3705E-04 | 1.7356E-04 | -2.2559E-05 |
| 12 | -76.554 | -1.5069E-02 | 5.25E-04 | -1.6777E-03 | 1.7991E-03 | -9.1455E-04 | 2.7921E-04 | -4.9967E-05 |
| 13 | -8.3044 | -8.8415E-03 | -3.6469E-03 | 2.6565E-03 | -1.3262E-03 | 5.1925E-04 | -1.364E-04 | 2.2178E-05 |
| 14 | -2.9832 | 5.6602E-03 | -4.7773E-03 | 1.137E-03 | -1.5537E-04 | -1.5457E-05 | 8.4655E-06 | -1.2641E-06 |
| 15 | 90 | -1.586E-02 | 1.1579E-03 | 2.9957E-04 | -1.1525E-04 | 1.1118E-05 | -1.8652E-07 | -1.8462E-08 |
| 16 | -12.278 | -9.7661E-03 | -4.8588E-03 | 1.4214E-03 | -2.3288E-04 | 3.2465E-05 | -4.8191E-06 | 5.124E-07 |
| 17 | 1.488 | -1.1257E-03 | -5.8625E-03 | 1.5052E-03 | -2.0931E-04 | 1.7253E-05 | -8.277E-07 | 2.1293E-08 |
| 19 | -0.72467 | -1.0336E-02 | 1.4636E-03 | -8.4186E-05 | 2.3318E-06 | 7.3009E-09 | -2.902E-09 | 9.8591E-11 |
| 20 | -90 | -9.8444E-03 | 9.4188E-04 | -5.0907E-05 | 4.6621E-07 | 1.1776E-07 | -7.929E-09 | 2.3754E-10 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | -2.8161E-06 | 2.208E-07 |
| 8 | -2.6502E-05 | 1.722E-06 |
| 10 | 1.3603E-05 | -6.8977E-07 |
| 11 | 1.2134E-06 | 0 |
| 12 | 4.8186E-06 | -1.9487E-07 |
| 13 | -1.9663E-06 | 7.1302E-08 |
| 14 | 8.8414E-08 | -2.3687E-09 |
| 15 | 5.9534E-10 | 0 |
| 16 | -2.8072E-08 | 5.9185E-10 |
| 17 | -2.2677E-10 | -1.635E-14 |
| 19 | -1.4993E-12 | 8.9789E-15 |
| 20 | -3.5144E-12 | 2.0672E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.22 | mm | 0.0369 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.91 | mm | 0.0633 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.11 | mm | 0.129 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 34.03 | mm | 0.272 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -64.4 | mm | 0.515 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 30.78 | mm | 0.246 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -24.7 | mm | 0.198 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 12.66 | mm | 0.101 | printed | TABLE-US-00006 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -7.65 | mm | 0.0612 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
