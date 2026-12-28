# Wide-angle lens, 7 elements, 6.343 mm, f/1.4

- lens: US10295785B2/embodiment-3
- source: US10295785B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.343
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.343 mm at
f/1.4, with a half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.463 | air | stop |
| 2 | 5.943297362 | 0.471 | 1.565 / 58 | element 1, asphere |
| 3 | 12.05981882 | 0.757 | air | asphere |
| 4 | -16.00200166 | 0.921 | 1.565 / 58 | element 2, asphere |
| 5 | -7.872563245 | 0.05 | air | asphere |
| 6 | 5.511420453 | 0.221 | 1.661 / 20.4 | element 3, asphere |
| 7 | 4.033391685 | 0.499 | air | asphere |
| 8 | 11.39500644 | 1.574 | 1.565 / 58 | element 4, asphere |
| 9 | -29.04385254 | 0.797 | air | asphere |
| 10 | -3.902515824 | 1.995 | 1.565 / 58 | element 5, asphere |
| 11 | -2.845464083 | 0.05 | air | asphere |
| 12 | -7.731776354 | 0.602 | 1.565 / 58 | element 6, asphere |
| 13 | -4.286482856 | 0.05 | air | asphere |
| 14 | 2.998926125 | 1.193 | 1.661 / 20.4 | element 7, asphere |
| 15 | 1.691880531 | 0.5 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 1.977 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 3.558329 | -2.19928E-03 | -1.113683E-04 | 1.210637E-05 | -3.86013E-06 |
| 3 | 20.7009 | -2.790054E-03 | -7.378107E-05 | 1.946572E-05 | -6.731351E-06 |
| 4 | 3.275456 | -6.426245E-03 | -9.149353E-04 | 2.335226E-04 | -3.780642E-05 |
| 5 | -6.81728 | -1.106666E-02 | 2.415431E-05 | 5.047735E-05 | -1.32894E-05 |
| 6 | -32.0495 | -4.122849E-03 | -9.09037E-04 | 7.747361E-05 | -1.17386E-05 |
| 7 | -15.15061 | -5.334425E-04 | -5.455424E-04 | 2.004404E-05 | -8.276344E-07 |
| 8 | -50 | -3.653394E-03 | 2.960608E-04 | -1.439689E-05 | -1.233331E-06 |
| 9 | 49.33667 | -3.045463E-03 | -8.096466E-05 | 1.139941E-05 | -7.211685E-07 |
| 10 | -4.47697 | -7.20899E-03 | 1.360152E-04 | 2.834872E-05 | -8.896623E-07 |
| 11 | -0.841821 | 1.461343E-03 | -8.637607E-05 | -5.897483E-06 | 6.255476E-07 |
| 12 | -50 | 2.331796E-03 | -1.472024E-04 | -7.166122E-07 | 8.614646E-08 |
| 13 | -15.90009 | 1.080285E-03 | -6.108133E-05 | -2.250728E-06 | 1.126373E-07 |
| 14 | -3.854211 | -3.301153E-03 | -1.3093E-05 | 7.858497E-07 | 8.267504E-09 |
| 15 | -2.855491 | -2.768878E-03 | 6.891661E-05 | -8.741562E-07 | 2.278791E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.3428 | mm | 0.0254 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.11 | mm | 0.161 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 26.27 | mm | 0.21 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.99 | mm | 0.192 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.65 | mm | 0.117 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.01 | mm | 0.0881 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.96 | mm | 0.128 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -9.17 | mm | 0.0734 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -24.1931): patent computes focal lengths at 555 nm;
  the table's indices are d-line (about 1% for high-dispersion elements).
