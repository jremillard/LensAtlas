# Miniature camera lens, 4 elements, 4.34 mm, f/2.69

- lens: US8982483B2/embodiment-4
- source: US8982483B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.34
- f_number: 2.69
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.34 mm at f/2.69, with a
half field of 33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.19 | air | stop |
| 2 | 1.61236 | 0.625 | 1.544 / 55.9 | element 1, asphere |
| 3 | 13.4771 | 0.357 | air | asphere |
| 4 | -1.83372 | 0.451 | 1.633 / 23.4 | element 2, asphere |
| 5 | -3.6792 | 0.617 | air | asphere |
| 6 | 5.848 | 0.85 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.57002 | 0.732 | air | asphere |
| 8 | -0.53146 | 0.368 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.83591 | 0.4 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.6967 | 2.16327E-02 | -3.48686E-02 | 8.4545E-02 | -1.18608E-01 | 1.5952E-03 |
| 3 | 6.63067 | -5.56811E-02 | -1.07224E-01 | 2.89332E-02 | -4.95659E-02 | -1.41754E-03 |
| 4 | 2.09961 | -3.3928E-02 | 3.08997E-02 | 4.20019E-02 | 6.62167E-02 | -5.19517E-04 |
| 5 | 6.27084 | -3.59175E-03 | 4.9875E-02 | 2.97319E-02 | 3.47707E-02 | -7.48993E-03 |
| 6 | 4.13705 | -6.39515E-02 | 1.23186E-04 | -8.21483E-03 | -1.46453E-03 | 6.3155E-04 |
| 7 | -2.62461 | -4.62482E-02 | -2.54651E-02 | 2.19546E-02 | -6.86056E-03 | 8.12357E-04 |
| 8 | -1.62426 | 1.3525E-02 | 1.20152E-02 | 3.86916E-03 | -2.17725E-03 | 2.47604E-04 |
| 9 | -2.32671 | 9.5314E-02 | -2.04111E-02 | -1.00582E-04 | 3.47033E-04 | -1.30068E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.34 | mm | 0.0174 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.38 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.74 | mm | 0.0379 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
