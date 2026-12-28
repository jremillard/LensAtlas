# Miniature camera lens, 6 elements, 8.36 mm, f/1.9

- lens: US10627603B2/embodiment-9
- source: US10627603B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.36
- f_number: 1.9
- half_field_deg: 19.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 8.36 mm at f/1.9, with a half field of 19.1 degrees.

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
- Half field: 19.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.086 | air | stop |
| 2 | 2.699 | 1.46 | 1.534 / 55.9 | element 1, asphere |
| 3 | 38.608 | 0.26 | air | asphere |
| 4 | 22.257 | 0.429 | 1.511 / 56.8 | element 2, asphere |
| 5 | -21.316 | 0.212 | air | asphere |
| 6 | 6.454 | 0.343 | 1.688 / 18.7 | element 3, asphere |
| 7 | 2.211 | 1.852 | air | asphere |
| 8 | -16.96 | 0.686 | 1.688 / 18.7 | element 4, asphere |
| 9 | -5.657 | 0.12 | air | asphere |
| 10 | 3.429 | 0.446 | 1.511 / 56.8 | element 5, asphere |
| 11 | 2.561 | 0.638 | air | asphere |
| 12 | 5.81 | 0.33 | 1.529 / 45.4 | element 6, asphere |
| 13 | 3.727 | 0.5 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.923 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.07651 | -6.5698E-04 | 1.0591E-04 | -1.3353E-05 | -7.276E-06 | 1.7004E-06 | 0 | 0 |
| 3 | 88.818 | -7.3636E-03 | 4.9334E-03 | -1.5593E-03 | 2.9248E-04 | -2.2073E-05 | 0 | 0 |
| 4 | -90 | -8.3424E-03 | 1.4802E-02 | -8.1147E-03 | 2.5416E-03 | -3.5279E-04 | 1.6517E-05 | 0 |
| 5 | -60.613 | 2.3418E-02 | -8.1476E-03 | 1.9821E-03 | -7.4654E-04 | 4.6465E-04 | -8.0761E-05 | 0 |
| 6 | -59.414 | 5.6905E-03 | -2.1405E-02 | 1.1661E-02 | -3.167E-03 | 5.8266E-04 | -7.0825E-05 | 0 |
| 7 | -1.2343 | -2.8261E-02 | 7.8623E-03 | 4.3634E-04 | 4.0962E-04 | -1.1373E-04 | 0 | 0 |
| 8 | 58.91 | 1.0529E-02 | -1.8625E-04 | -4.3677E-04 | 7.9249E-05 | 8.52E-06 | 0 | 0 |
| 9 | -36.538 | -4.473E-02 | 3.4431E-02 | -1.6203E-02 | 4.5862E-03 | -7.9192E-04 | 7.4619E-05 | -2.3689E-06 |
| 10 | -9.5947 | -6.9377E-02 | 2.8731E-02 | -1.0676E-02 | 2.1422E-03 | -2.6039E-04 | 1.3421E-05 | 8.0017E-07 |
| 11 | -3.3695 | -4.9303E-02 | 1.3239E-02 | -1.9996E-03 | -2.6116E-04 | 1.3359E-04 | -1.7996E-05 | 7.7769E-07 |
| 12 | 0.67415 | -9.0432E-02 | 2.9831E-02 | -6.9315E-03 | 9.3257E-04 | -7.3247E-05 | 2.8501E-06 | -1.0295E-07 |
| 13 | -18.685 | -6.1088E-02 | 1.6338E-02 | -3.5102E-03 | 4.1947E-04 | -2.9611E-05 | 2.0279E-06 | -9.3193E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.36 | mm | 0.0334 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.36 | mm | 0.0429 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 21.38 | mm | 0.171 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.05 | mm | 0.0404 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.04 | mm | 0.0963 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -23.99 | mm | 0.192 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -20.78 | mm | 0.166 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
