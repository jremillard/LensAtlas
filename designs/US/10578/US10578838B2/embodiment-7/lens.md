# Miniature camera lens, 5 elements, 5.12 mm, f/2.69

- lens: US10578838B2/embodiment-7
- source: US10578838B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.12
- f_number: 2.69
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.12 mm at f/2.69, with a half field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.404 | air | stop |
| 2 | 1.345 | 0.556 | 1.545 / 56.1 | element 1, asphere |
| 3 | 15.894 | 0.03 | air | asphere |
| 4 | 282.311 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.574 | 0.166 | air | asphere |
| 6 | infinity | 0.318 | air |  |
| 7 | -50.672 | 0.386 | 1.66 / 20.4 | element 3, asphere |
| 8 | -13.888 | 0.285 | air | asphere |
| 9 | -3.683 | 0.25 | 1.614 / 26 | element 4, asphere |
| 10 | -3.916 | 1.18 | air | asphere |
| 11 | -9.8 | 0.419 | 1.544 / 56 | element 5, asphere |
| 12 | 3.14 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.518 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.24597 | 4.3306E-03 | 5.2044E-02 | -7.4108E-02 | 6.6749E-02 | -9.1206E-03 | 0 | 0 |
| 3 | -81.872 | -8.1484E-03 | 1.5824E-01 | -2.9077E-01 | 3.9546E-01 | -2.2835E-01 | 0 | 0 |
| 4 | 90 | 5.2908E-02 | 1.5771E-01 | -4.7553E-01 | 9.0698E-01 | -8.3696E-01 | 2.6331E-01 | 0 |
| 5 | -2.51 | 9.4133E-02 | 3.122E-01 | -1.5611E+00 | 4.3511E+00 | -5.7906E+00 | 3.1195E+00 | 0 |
| 7 | -93.353 | -4.853E-02 | 2.7219E-01 | -2.2489E+00 | 7.9335E+00 | -1.4227E+01 | 1.2642E+01 | -4.3166E+00 |
| 8 | 25.627 | -8.8092E-02 | 8.8941E-02 | -1.0442E+00 | 2.3972E+00 | -2.5362E+00 | 9.5069E-01 | 1.1482E-01 |
| 9 | -83.291 | -2.4582E-01 | 3.3663E-01 | -1.2468E+00 | 1.2656E+00 | 2.4226E-02 | -1.0172E+00 | 5.7437E-01 |
| 10 | -12.864 | -8.327E-03 | 8.6702E-02 | -4.9679E-01 | 8.0421E-01 | -5.4771E-01 | 1.6683E-01 | -1.7896E-02 |
| 11 | -83.947 | -2.8589E-01 | 3.2146E-01 | -2.9037E-01 | 1.6859E-01 | -5.8959E-02 | 1.2156E-02 | -1.3652E-03 |
| 12 | -45.897 | -1.3949E-01 | 1.0162E-01 | -5.4255E-02 | 1.2277E-02 | 2.1728E-03 | -2.1612E-03 | 5.8597E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 6.4505E-05 | 0 |
| 12 | -7.4752E-05 | 3.8163E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.12 | mm | 0.0205 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 28.87 | mm | 0.231 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -170.36 | mm | 1.36 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.32 | mm | 0.0346 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
