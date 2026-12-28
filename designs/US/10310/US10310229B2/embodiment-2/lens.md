# Miniature camera lens, 6 elements, 3.95 mm, f/2.19

- lens: US10310229B2/embodiment-2
- source: US10310229B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 2.19
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.95 mm at f/2.19, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.325 | 0.2 | 1.66 / 20.3 | element 1, asphere |
| 2 | 2.098 | 0.369 | air | asphere |
| 3 | infinity | -0.21 | air | stop |
| 4 | 1.417 | 0.609 | 1.544 / 55.9 | element 2, asphere |
| 5 | -35.275 | 0.052 | air | asphere |
| 6 | -11.423 | 0.245 | 1.66 / 20.3 | element 3, asphere |
| 7 | 6.251 | 0.324 | air | asphere |
| 8 | 8.761 | 0.299 | 1.66 / 20.3 | element 4, asphere |
| 9 | 19.016 | 0.507 | air | asphere |
| 10 | -95.161 | 0.4 | 1.66 / 20.3 | element 5, asphere |
| 11 | 11.249 | 0.27 | air | asphere |
| 12 | 2 | 0.698 | 1.534 / 55.9 | element 6, asphere |
| 13 | 1.388 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.427 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.507 | -7.3448E-02 | -1.1558E-02 | -9.8315E-03 | 3.2691E-02 | -1.7959E-02 | 2.232E-03 | 0 |
| 2 | -8.0706 | -8.2364E-02 | -4.4127E-02 | 5.6952E-02 | 7.9889E-03 | -3.4313E-02 | 1.4608E-02 | -2.1546E-03 |
| 4 | -1.0795 | -1.3643E-02 | 8.0637E-03 | 8.7113E-02 | -2.1449E-01 | 2.6497E-01 | -1.4693E-01 | 0 |
| 5 | -89.985 | -2.2485E-02 | 5.7222E-02 | -4.6606E-01 | 1.2404E+00 | -1.3553E+00 | 4.9183E-01 | 0 |
| 6 | -90 | -1.3245E-02 | 1.2514E-01 | -4.3261E-01 | 1.1455E+00 | -1.2778E+00 | 4.9971E-01 | 0 |
| 7 | -6.2575 | 2.5266E-02 | 1.1164E-01 | -1.4654E-01 | 3.0604E-01 | -3.2906E-01 | 1.6911E-01 | 0 |
| 8 | -76.687 | -1.1475E-01 | 5.3844E-02 | -2.5616E-01 | 5.3033E-01 | -7.2075E-01 | 5.0922E-01 | -1.2446E-01 |
| 9 | 15.138 | -1.1179E-01 | 3.5275E-02 | -1.4155E-01 | 2.193E-01 | -1.9552E-01 | 8.2112E-02 | 0 |
| 10 | -50 | -9.5241E-02 | -3.5873E-03 | 1.9864E-01 | -6.6732E-01 | 8.107E-01 | -4.8158E-01 | 1.0995E-01 |
| 11 | -1 | -2.9345E-01 | 4.8776E-01 | -5.8848E-01 | 4.3091E-01 | -1.9456E-01 | 4.8817E-02 | -5.0876E-03 |
| 12 | -15.441 | -2.9703E-01 | 1.9512E-01 | -8.6705E-02 | 2.5594E-02 | -4.4986E-03 | 4.2279E-04 | -1.6477E-05 |
| 13 | -6.2933 | -9.5931E-02 | 3.8509E-02 | -1.0432E-02 | 1.3631E-03 | -1.1748E-05 | -1.6719E-05 | 1.2591E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -50.21 | mm | 0.402 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.09 | mm | 0.0487 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 24.32 | mm | 0.195 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.21 | mm | 0.122 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -14.08 | mm | 0.113 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
