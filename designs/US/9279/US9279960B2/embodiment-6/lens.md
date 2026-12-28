# Miniature camera lens, 6 elements, 4.11 mm, f/1.87

- lens: US9279960B2/embodiment-6
- source: US9279960B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 1.87
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile terminal". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.11 mm at f/1.87, with a half field of 36.5 degrees.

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
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.741 | 0.78 | 1.544 / 55.9 | element 1, asphere |
| 2 | 118.873 | -0.025 | air | asphere |
| 3 | infinity | 0.075 | air | stop |
| 4 | -67.735 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.489 | 0.504 | air | asphere |
| 6 | 8.052 | 0.221 | 1.639 / 23.5 | element 3, asphere |
| 7 | 6.822 | 0.322 | air | asphere |
| 8 | -3.802 | 0.595 | 1.544 / 55.9 | element 4, asphere |
| 9 | -4.756 | 0.05 | air | asphere |
| 10 | -9.697 | 0.329 | 1.544 / 55.9 | element 5, asphere |
| 11 | -9.694 | 0.052 | air | asphere |
| 12 | 1.263 | 0.8 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.268 | 0.8 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.64753 | -2.029E-02 | 1.2197E-02 | -5.3723E-02 | 5.1906E-02 | -2.9213E-02 | 2.51E-03 | 0 |
| 2 | -1 | -7.6502E-02 | 1.4277E-01 | -1.6745E-01 | 9.3589E-02 | -2.7954E-02 | 3.8796E-03 | 0 |
| 4 | -1 | -8.2842E-02 | 2.5162E-01 | -3.2066E-01 | 2.6216E-01 | -1.2303E-01 | 3.1066E-02 | 0 |
| 5 | -20 | -4.5686E-03 | 1.6486E-01 | -3.2605E-01 | 4.4299E-01 | -3.324E-01 | 1.0985E-01 | 0 |
| 6 | -1 | -1.4581E-01 | -9.3509E-02 | 1.109E-01 | -9.4063E-02 | -1.1869E-01 | 2.0298E-01 | -7.0123E-02 |
| 7 | 1 | -1.1697E-01 | -7.0881E-02 | 1.7357E-01 | -2.4735E-01 | 1.876E-01 | -6.1716E-02 | 7.7293E-03 |
| 8 | -3.3526 | -1.6507E-01 | 1.3288E-01 | -4.494E-02 | 9.7447E-03 | -1.442E-03 | 1.1259E-04 | 0 |
| 9 | 2.9007 | -4.5874E-01 | 6.3344E-01 | -6.8376E-01 | 5.0727E-01 | -2.2874E-01 | 5.6589E-02 | -5.8554E-03 |
| 10 | -20 | 2.4877E-01 | -2.328E-01 | 1.0355E-01 | -2.915E-02 | 4.7852E-03 | -3.306E-04 | 0 |
| 11 | -20 | 3.3473E-01 | -2.8926E-01 | 1.3684E-01 | -4.0892E-02 | 7.4416E-03 | -7.4944E-04 | 3.1845E-05 |
| 12 | -2.7986 | -2.2592E-01 | 1.4878E-01 | -5.3186E-02 | 1.1371E-02 | -1.4486E-03 | 1.0184E-04 | -3.0538E-06 |
| 13 | -3.1723 | -1.1429E-01 | 5.1415E-02 | -1.6342E-02 | 3.5716E-03 | -4.7945E-04 | 3.5181E-05 | -1.0791E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.24 | mm | 0.0259 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.58 | mm | 0.0526 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -75.15 | mm | 0.601 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -44.67 | mm | 0.357 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1454.94 | mm | 11.6 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.53 | mm | 0.0842 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
