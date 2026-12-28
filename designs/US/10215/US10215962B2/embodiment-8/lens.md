# Wide-angle lens, 6 elements, 1.38 mm, f/2.4

- lens: US10215962B2/embodiment-8
- source: US10215962B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.38
- f_number: 2.4
- half_field_deg: 92
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.38 mm at f/2.4, with a half field of 92 degrees.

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
- Half field: 92.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.891 | 0.8 | 1.545 / 56 | element 1, asphere |
| 2 | 0.888 | 2.476 | air | asphere |
| 3 | -23.256 | 0.6 | 1.614 / 26 | element 2, asphere |
| 4 | 47.619 | 0.291 | air | asphere |
| 5 | -5.867 | 1.5 | 1.639 / 23.5 | element 3, asphere |
| 6 | -2.159 | -0.05 | air | asphere |
| 7 | infinity | 0.425 | air | stop |
| 8 | 3.552 | 1.463 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.514 | 0.041 | air | asphere |
| 10 | -1.141 | 0.58 | 1.66 / 20.4 | element 5, asphere |
| 11 | 41.045 | 0.085 | air | asphere |
| 12 | 2.148 | 1.978 | 1.544 / 56 | element 6, asphere |
| 13 | -5.045 | 0.964 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.691 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.216 | -4.1923E-03 | 2.856E-04 | -7.4936E-06 | 8.0354E-08 | 0 | 0 | 0 |
| 2 | -1.0135 | 2.0928E-02 | 2.0054E-02 | -4.1515E-03 | 0 | 0 | 0 | 0 |
| 3 | 9.0315 | -1.4968E-02 | 2.9433E-03 | -2.3914E-02 | 2.1165E-02 | -6.6016E-03 | 7.1592E-04 | 0 |
| 4 | 8.1143 | 8.4641E-03 | 7.8944E-02 | -2.0987E-01 | 2.8587E-01 | -1.9004E-01 | 5.4016E-02 | 0 |
| 5 | -68.326 | -5.7257E-02 | 4.6433E-02 | -8.5164E-02 | 6.0398E-02 | -2.295E-02 | 0 | 0 |
| 6 | -8.7608 | -1.5184E-01 | 1.0168E-01 | -8.8833E-02 | 5.1596E-02 | -1.2634E-02 | 0 | 0 |
| 8 | -60.771 | 9.122E-02 | -2.2164E-01 | 2.7872E-01 | -2.022E-01 | 5.682E-02 | 0 | 0 |
| 9 | -0.37002 | -3.712E-01 | 7.6333E-01 | -7.2476E-01 | 3.724E-01 | -1.0548E-01 | 1.3471E-02 | 0 |
| 10 | -1.3504 | -1.1324E-01 | 3.5908E-01 | -3.4955E-01 | 1.4566E-01 | -2.6022E-02 | 1.6551E-03 | 0 |
| 11 | 70.471 | 1.3024E-01 | -1.2152E-01 | 7.9445E-02 | -3.8363E-02 | 1.2154E-02 | -2.2028E-03 | 1.7095E-04 |
| 12 | -8.9061 | 3.3954E-03 | 2.7158E-03 | -1.0443E-03 | 2.7094E-05 | 9.4809E-05 | -2.2735E-05 | 1.5791E-06 |
| 13 | -6.1143 | -5.284E-02 | 2.8573E-02 | -1.3746E-02 | 5.3314E-03 | -1.3257E-03 | 1.8741E-04 | -1.1195E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.74 | mm | 0.0219 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -25.38 | mm | 0.203 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.62 | mm | 0.037 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.17 | mm | 0.0174 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.67 | mm | 0.0134 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.07 | mm | 0.0246 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
