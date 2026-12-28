# Miniature camera lens, 5 elements, 5.19 mm, f/2.66

- lens: US10437017B2/embodiment-9
- source: US10437017B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.19
- f_number: 2.66
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 5.19 mm at f/2.66, with a half field of 30.1 degrees.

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
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.408 | air | stop |
| 2 | 1.399 | 0.724 | 1.544 / 56 | element 1, asphere |
| 3 | 10.507 | 0.209 | air | asphere |
| 4 | -9.563 | 0.237 | 1.642 / 22.5 | element 2, asphere |
| 5 | 3.874 | 0.264 | air | asphere |
| 6 | infinity | 0.075 | air |  |
| 7 | 688.857 | 0.333 | 1.66 / 20.4 | element 3, asphere |
| 8 | -11.938 | 0.978 | air | asphere |
| 9 | 2.184 | 0.362 | 1.511 / 56.8 | element 4, asphere |
| 10 | 1.51 | 0.339 | air | asphere |
| 11 | -39.496 | 0.663 | 1.66 / 20.4 | element 5, asphere |
| 12 | 103.916 | 0.3 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.414 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20897 | 1.0995E-02 | 1.1509E-02 | 1.3012E-02 | -1.5546E-02 | 1.4841E-02 | 0 | 0 |
| 3 | 61.561 | -1.7695E-02 | 1.1124E-01 | -1.7753E-01 | 1.8094E-01 | -9.1529E-02 | 0 | 0 |
| 4 | -24.95 | -1.5148E-02 | 2.8617E-01 | -4.8742E-01 | 3.9094E-01 | -1.7566E-01 | 0 | 0 |
| 5 | -33.329 | 4.5461E-02 | 4.4508E-01 | -1.0804E+00 | 2.0368E+00 | -2.1965E+00 | 1.006E+00 | 0 |
| 7 | -99 | -1.9714E-01 | 2.8634E-01 | -3.2497E-01 | 5.4283E-01 | -4.7895E-01 | 1.4808E-01 | 0 |
| 8 | -99 | -1.6002E-01 | 2.3315E-01 | -2.7941E-01 | 3.9474E-01 | -2.669E-01 | 6.1849E-02 | 0 |
| 9 | -1.7361 | -2.7402E-01 | 1.2123E-01 | -9.5814E-02 | 6.7509E-02 | -2.5542E-02 | 4.8595E-03 | -3.7016E-04 |
| 10 | -5.2037 | -1.2677E-01 | 2.2166E-02 | 2.2496E-03 | -4.7893E-03 | 2.3748E-03 | -5.5315E-04 | 4.8345E-05 |
| 11 | 61.887 | -6.3145E-02 | 3.6785E-02 | -1.2981E-02 | 2.4654E-03 | -1.9165E-04 | -4.9096E-06 | 1.108E-06 |
| 12 | -99 | -6.2831E-02 | 1.7402E-02 | 2.2699E-03 | -2.789E-03 | 7.1875E-04 | -8.0644E-05 | 3.4282E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.19 | mm | 0.0208 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.27 | mm | 0.0342 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.78 | mm | 0.142 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.7 | mm | 0.0936 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -43.28 | mm | 0.346 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
