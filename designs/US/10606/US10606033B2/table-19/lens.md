# Wide-angle lens, 7 elements, 3.316 mm, f/1.4

- lens: US10606033B2/table-19
- source: US10606033B2
- example: Table 19, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.316
- f_number: 1.4
- half_field_deg: 87.37
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 10 aspheric surfaces. The focal length is 3.316 mm at
f/1.4, with a half field of 87.37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 87.3705 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.29254245 | 1.99 | 1.639 / 44.87 | element 1 |
| 2 | 9.844238877 | 6.296 | air |  |
| 3 | -164.7285033 | 2.485 | 1.565 / 58 | element 2, asphere |
| 4 | 5.376385792 | 5.734 | air | asphere |
| 5 | 23.47040742 | 7.11 | 1.648 / 33.79 | element 3 |
| 6 | -16.90359516 | 6.481 | air |  |
| 7 | infinity | 1.169 | air | stop |
| 8 | 8.685880265 | 4.789 | 1.565 / 58 | element 4, asphere |
| 9 | -23.09032051 | 0.05 | air | asphere |
| 10 | 15.44890532 | 1.272 | 1.661 / 20.4 | element 5, asphere |
| 11 | 3.806876475 | 0.166 | air | asphere |
| 12 | 5.162390835 | 4.364 | 1.565 / 58 | element 6, asphere |
| 13 | 27.70469458 | 1.991 | air | asphere |
| 14 | 6.965522462 | 4.028 | 1.565 / 58 | element 7, asphere |
| 15 | 41.08239212 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.771 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 12.8103 | 1.523645E-05 | -2.352972E-06 | 2.77541E-08 | -1.440192E-10 |
| 4 | -0.6469935 | -4.295288E-05 | -1.056579E-05 | 7.161477E-08 | -8.171101E-10 |
| 8 | -0.8696638 | 2.89905E-04 | 5.466115E-06 | -1.002115E-07 | 4.76386E-09 |
| 9 | 7.740431 | 1.881134E-04 | -3.75048E-05 | 1.464635E-06 | -1.817766E-08 |
| 10 | -50 | -2.122113E-03 | 1.258015E-05 | 2.174555E-07 | 6.305449E-10 |
| 11 | -2.827263 | -6.220064E-04 | 2.39357E-05 | -6.219053E-07 | 2.194549E-08 |
| 12 | -1.446874 | -5.00768E-04 | 3.235235E-06 | 1.233229E-06 | -1.91461E-08 |
| 13 | -42.56547 | -6.188593E-04 | 4.045809E-05 | -9.17447E-08 | 3.374409E-08 |
| 14 | -3.515176 | 1.863859E-04 | -9.260614E-06 | -2.717066E-07 | 7.858183E-09 |
| 15 | 42.54684 | 1.061026E-04 | -3.546982E-05 | -1.854888E-07 | 2.087855E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3159 | mm | 0.0133 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.709 | mm | 0.142 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.138 | mm | 0.0731 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.217 | mm | 0.13 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.778 | mm | 0.0942 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.922 | mm | 0.0634 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.462 | mm | 0.0837 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 14.193 | mm | 0.114 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -7.98992): printed element focal length is about 1%
  off the listed index (high-dispersion n=1.661 element), apparently computed at another wavelength.
