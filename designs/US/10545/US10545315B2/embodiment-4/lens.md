# Camera lens, 5 elements, 10.64 mm, f/2.6

- lens: US10545315B2/embodiment-4
- source: US10545315B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.64
- f_number: 2.6
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 10.64 mm at f/2.6, with a half field of 15.1 degrees.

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
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8 | air | stop |
| 2 | 2.845 | 1.428 | 1.545 / 56.1 | element 1, asphere |
| 3 | -77.399 | 0.114 | air | asphere |
| 4 | -11.514 | 0.35 | 1.65 / 21.5 | element 2, asphere |
| 5 | 7.232 | 0.6 | air | asphere |
| 6 | infinity | 0.543 | air |  |
| 7 | 5.576 | 1.147 | 1.661 / 20.3 | element 3, asphere |
| 8 | -8.33 | 0.21 | air | asphere |
| 9 | -4.022 | 0.354 | 1.65 / 21.5 | element 4, asphere |
| 10 | 57.201 | 1.462 | air | asphere |
| 11 | -4.175 | 0.446 | 1.544 / 56 | element 5, asphere |
| 12 | -9.265 | 1.41 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 1.615 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.13055 | -1.7456E-03 | 1.549E-04 | -2.6536E-04 | 3.2931E-05 | 2.7701E-06 | -1.3683E-06 | 0 |
| 3 | -99 | 5.6829E-03 | -4.8483E-03 | 2.354E-03 | -5.3228E-04 | -4.8238E-06 | 1.0156E-05 | 0 |
| 4 | 22.373 | 2.7893E-02 | -1.0592E-02 | 4.936E-03 | -1.1786E-03 | 7.331E-06 | 2.238E-05 | 0 |
| 5 | -15.381 | 2.8517E-02 | -4.7839E-03 | 1.7526E-03 | 7.3012E-04 | -7.3245E-04 | 1.2962E-04 | 0 |
| 7 | -2.4334 | -1.7864E-02 | 2.8872E-03 | -3.0046E-03 | 2.6509E-03 | -1.1357E-03 | 1.5606E-04 | 0 |
| 8 | -99 | -7.5631E-02 | 3.7874E-02 | -1.2384E-02 | 1.8004E-03 | -5.257E-05 | -8.4016E-06 | 0 |
| 9 | -48.049 | -7.3537E-03 | 6.6338E-02 | -8.4519E-02 | 5.7729E-02 | -2.3587E-02 | 5.3967E-03 | -5.2856E-04 |
| 10 | -99 | 1.3057E-01 | -3.785E-02 | -5.4509E-03 | 9.1511E-03 | -3.6534E-03 | 9.9616E-04 | -1.5587E-04 |
| 11 | 4.401 | -1.1383E-02 | 3.722E-02 | -7.0828E-02 | 6.5383E-02 | -3.3398E-02 | 8.93E-03 | -9.8021E-04 |
| 12 | 19.381 | -1.6587E-02 | 1.0011E-02 | -1.7604E-02 | 1.2965E-02 | -5.2242E-03 | 1.092E-03 | -9.4178E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.64 | mm | 0.0426 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.07 | mm | 0.0406 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.78 | mm | 0.0542 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.23 | mm | 0.0418 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.76 | mm | 0.0461 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.41 | mm | 0.115 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
