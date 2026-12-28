# Miniature camera lens, 5 elements, 4.99 mm, f/2.6

- lens: US10578838B2/embodiment-1
- source: US10578838B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.99
- f_number: 2.6
- half_field_deg: 33.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.99 mm at f/2.6, with a half field of 33.2 degrees.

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
- Half field: 33.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.392 | air | stop |
| 2 | 1.387 | 0.59 | 1.545 / 56 | element 1, asphere |
| 3 | 6.667 | 0.19 | air | asphere |
| 4 | -8.733 | 0.27 | 1.681 / 18.7 | element 2, asphere |
| 5 | 6.807 | 0.183 | air | asphere |
| 6 | infinity | 0.169 | air |  |
| 7 | 74.539 | 0.446 | 1.65 / 21.5 | element 3, asphere |
| 8 | -10.78 | 0.653 | air | asphere |
| 9 | -4.524 | 0.323 | 1.584 / 28.2 | element 4, asphere |
| 10 | -3.07 | 0.971 | air | asphere |
| 11 | -2.027 | 0.32 | 1.544 / 55.9 | element 5, asphere |
| 12 | infinity | 0.3 | air | asphere |
| 13 | infinity | 0.175 | 1.517 / 64.2 |  |
| 14 | infinity | 0.339 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.69029 | -3.9972E-02 | 1.6028E-01 | -1.1676E+00 | 4.611E+00 | -1.1463E+01 | 1.7876E+01 | -1.7028E+01 |
| 3 | 6.6511 | -3.8756E-04 | 8.7393E-02 | -5.3386E-01 | 3.0822E+00 | -1.0539E+01 | 2.2483E+01 | -2.9044E+01 |
| 4 | 89.897 | 7.6386E-02 | -1.5911E-01 | 2.0266E+00 | -1.0033E+01 | 2.963E+01 | -5.3903E+01 | 5.8937E+01 |
| 5 | -13.238 | 5.3243E-02 | 5.5133E-01 | -4.1735E+00 | 2.3581E+01 | -8.2593E+01 | 1.805E+02 | -2.3877E+02 |
| 7 | 90 | -1.0524E-01 | -8.0546E-02 | 4.5157E-01 | -1.1287E+00 | 2.0514E+00 | -2.6113E+00 | 2.3993E+00 |
| 8 | -19.806 | -1.2209E-01 | 6.3303E-02 | -4.8264E-01 | 1.7394E+00 | -3.6039E+00 | 4.6651E+00 | -3.6964E+00 |
| 9 | 3.9617 | 5.9306E-04 | -5.175E-02 | -3.984E-01 | 1.058E+00 | -1.5813E+00 | 1.4349E+00 | -7.539E-01 |
| 10 | -6.8195 | 6.9263E-02 | -1.1475E-01 | 2.5594E-02 | 1.8698E-02 | -2.3712E-02 | 2.2972E-02 | -1.261E-02 |
| 11 | -1.5023 | 8.0346E-02 | -5.9756E-02 | 2.1205E-02 | -2.7673E-03 | -9.3139E-04 | 5.6769E-04 | -1.2639E-04 |
| 12 | 0 | -3.0997E-03 | -8.1723E-03 | -1.8845E-03 | 3.2523E-03 | -1.5173E-03 | 3.8461E-04 | -5.7327E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 9.0525E+00 | -2.0636E+00 |
| 3 | 2.0849E+01 | -6.3854E+00 |
| 4 | -3.5396E+01 | 8.9104E+00 |
| 5 | 1.7495E+02 | -5.4518E+01 |
| 7 | -1.2812E+00 | 2.6854E-01 |
| 8 | 1.655E+00 | -3.1784E-01 |
| 9 | 2.1162E-01 | -2.4592E-02 |
| 10 | 3.2828E-03 | -3.2342E-04 |
| 11 | 1.3463E-05 | -5.6728E-07 |
| 12 | 4.7637E-06 | -1.6995E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.99 | mm | 0.02 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.58 | mm | 0.0446 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.51 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.11 | mm | 0.121 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.73 | mm | 0.0298 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
