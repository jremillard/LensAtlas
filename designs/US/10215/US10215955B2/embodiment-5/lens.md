# Wide-angle lens, 5 elements, 2.64 mm, f/2.25

- lens: US10215955B2/embodiment-5
- source: US10215955B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.64
- f_number: 2.25
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.64 mm at f/2.25, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.599 | 0.41 | 1.544 / 55.9 | element 1, asphere |
| 2 | 3.945 | 0.046 | air | asphere |
| 3 | infinity | 0.168 | air | stop |
| 4 | -8.423 | 0.427 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.731 | 0.038 | air | asphere |
| 6 | -9.617 | 0.288 | 1.66 / 20.4 | element 3, asphere |
| 7 | 9.755 | 0.286 | air | asphere |
| 8 | -1.446 | 0.895 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.683 | 0.045 | air | asphere |
| 10 | 3.353 | 0.571 | 1.58 / 35.1 | element 5, asphere |
| 11 | 0.734 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.56816 | -3.1789E-02 | -3.8803E-02 | -2.9993E-03 | -2.2061E-01 | 0 | 0 | 0 |
| 2 | -88.815 | 1.1234E-01 | -4.782E-01 | 1.3145E-01 | -9.6545E-03 | 0 | 0 | 0 |
| 4 | -13.651 | -1.2665E-01 | -1.5521E-01 | -8.3604E-02 | -2.0529E+00 | 2.9565E+00 | 0 | 0 |
| 5 | 0.39113 | -4.232E-01 | 3.5705E-01 | 1.2803E+00 | -6.4127E+00 | 6.1547E+00 | 0 | 0 |
| 6 | 49.983 | -6.9404E-01 | 1.068E+00 | -3.3843E+00 | 9.1147E+00 | -1.8272E+01 | 1.3836E+01 | 0 |
| 7 | -23.891 | -2.7415E-01 | 1.2349E-02 | 2.1861E-01 | -3.5417E-01 | 1.4377E-01 | 5.4273E-02 | 0 |
| 8 | -0.14673 | -7.943E-02 | 3.4096E-01 | -1.9295E+00 | 4.4606E+00 | -4.6179E+00 | 2.3204E+00 | -4.6289E-01 |
| 9 | -1.5745 | 2.1687E-01 | -8.9576E-01 | 1.6425E+00 | -2.0494E+00 | 1.5667E+00 | -6.224E-01 | 9.8032E-02 |
| 10 | -5.8149 | -1.4459E-01 | 2.2401E-02 | 7.1447E-03 | -1.5047E-04 | -2.8436E-03 | 6.4937E-04 | 0 |
| 11 | -4.7737 | -8.3174E-02 | 3.51E-02 | -1.2386E-02 | 3.2811E-03 | -6.1646E-04 | 6.6035E-05 | -2.9173E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.64 | mm | 0.0106 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.66 | mm | 0.0373 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.92 | mm | 0.0314 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.29 | mm | 0.0583 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.68 | mm | 0.0134 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.76 | mm | 0.0141 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
