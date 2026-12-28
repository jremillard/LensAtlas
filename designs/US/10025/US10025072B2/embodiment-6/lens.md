# Wide-angle lens, 6 elements, 2.11 mm, f/2.25

- lens: US10025072B2/embodiment-6
- source: US10025072B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 2.25
- half_field_deg: 50.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.11 mm at f/2.25, with a half field of 50.1 degrees.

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
- Half field: 50.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.041 | air | stop |
| 2 | 1.71 | 0.295 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.522 | 0.138 | air | asphere |
| 4 | -31.903 | 0.343 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.666 | -0.206 | air | asphere |
| 6 | infinity | 0.263 | air |  |
| 7 | -41.17 | 0.21 | 1.66 / 20.4 | element 3, asphere |
| 8 | 82.566 | 0.154 | air | asphere |
| 9 | -1.049 | 0.474 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.636 | 0.03 | air | asphere |
| 11 | -1.916 | 0.3 | 1.66 / 20.4 | element 5, asphere |
| 12 | -4.562 | 0.03 | air | asphere |
| 13 | 0.735 | 0.351 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.522 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.233 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.11227 | -1.0941E-01 | 5.3349E-02 | -9.999E-01 | -1.4105E+00 | 0 | 0 | 0 |
| 3 | -67.961 | -7.8108E-02 | -1.8743E+00 | 4.8748E+00 | -1.7086E+01 | 0 | 0 | 0 |
| 4 | -70.655 | -2.6449E-01 | -3.8029E-01 | -8.864E+00 | 2.998E+01 | -8.1729E+01 | 0 | 0 |
| 5 | -4.9796 | -7.2635E-01 | 1.411E-01 | -4.9022E+00 | 1.0819E+01 | -5.7105E+00 | 0 | 0 |
| 7 | -77.49 | -9.9047E-01 | 9.3876E-01 | -1.3936E+01 | 4.0528E+01 | -3.9333E+01 | 1.2303E+01 | 0 |
| 8 | -19.667 | -1.0025E-01 | -1.9836E+00 | 3.4926E+00 | -2.5855E+00 | 1.014E+00 | -1.7925E-01 | 0 |
| 9 | -9.3044 | -7.9895E-01 | -3.3396E-01 | 3.1577E+00 | -1.1328E+00 | -3.0123E+00 | 2.5245E+00 | -5.3553E-01 |
| 10 | -1.889 | -4.354E-01 | 8.279E-01 | -3.2875E+00 | 7.3319E+00 | -6.8167E+00 | 2.8247E+00 | -4.3816E-01 |
| 11 | -1 | 8.755E-01 | -9.6562E-01 | 3.0659E-01 | 1.7739E-01 | -2.1787E-01 | 8.003E-02 | -1.0088E-02 |
| 12 | -90 | 7.3665E-01 | -1.098E+00 | 8.1088E-01 | -3.6224E-01 | 9.8377E-02 | -1.4842E-02 | 9.3709E-04 |
| 13 | -3.527 | -2.6085E-02 | -2.782E-01 | 2.2953E-01 | -8.2246E-02 | 1.5369E-02 | -1.4225E-03 | 4.7712E-05 |
| 14 | -3.2662 | -1.0634E-01 | -6.075E-02 | 7.2415E-02 | -3.0312E-02 | 5.9642E-03 | -5.1013E-04 | 1.2843E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.00844 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.88 | mm | 0.039 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.33 | mm | 0.0426 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -41.6 | mm | 0.333 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.12 | mm | 0.017 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.24 | mm | 0.0419 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.86 | mm | 0.0629 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
