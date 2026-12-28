# Miniature camera lens, 4 elements, 2.93 mm, f/2.4

- lens: US8405919B2/embodiment-4
- source: US8405919B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.4
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.93 mm at f/2.4, with a half field
of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.53959 | 0.53 | 1.544 / 55.9 | element 1, asphere |
| 2 | -13.4698 | 0.022 | air | asphere |
| 3 | infinity | 0.354 | air | stop |
| 4 | 2.77821 | 0.262 | 1.53 / 55.8 | element 2, asphere |
| 5 | 1.89237 | 0.428 | air | asphere |
| 6 | -2.68567 | 0.625 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.65735 | 0.07 | air | asphere |
| 8 | 1.66352 | 0.309 | 1.53 / 55.8 | element 4, asphere |
| 9 | 0.54309 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.416 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.80271 | -3.20907E-02 | -8.61624E-02 | 6.73102E-02 | -1.39356E-01 | 5.44924E-02 | 0 |
| 2 | -3.71459 | -1.67511E-01 | 3.98284E-02 | -1.65231E-01 | 3.07496E-01 | -2.11803E-01 | 0 |
| 4 | 3.75685 | -3.42877E-01 | -3.82477E-02 | 6.4573E-03 | 4.12355E-01 | -1.09434E-01 | -9.71971E-02 |
| 5 | 0.0372465 | -2.01865E-01 | -1.0279E-01 | 1.11264E-01 | 7.9916E-02 | -2.0956E-01 | 1.49611E-01 |
| 6 | -13.6576 | 7.9877E-02 | -1.21614E-01 | 1.55182E-01 | -1.74899E-01 | 9.22729E-02 | -4.60717E-02 |
| 7 | -4.17314 | -1.58522E-01 | 6.56962E-02 | 9.04205E-02 | -5.84104E-02 | 1.74592E-02 | -5.73781E-03 |
| 8 | -6.87488 | -2.30986E-01 | 1.04081E-01 | -1.99279E-02 | -6.68312E-04 | 1.51344E-03 | -3.32728E-04 |
| 9 | -4.44098 | -1.59404E-01 | 7.7447E-02 | -2.88514E-02 | 5.15643E-03 | -1.08053E-04 | -6.53602E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.97 | mm | 0.0318 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.48 | mm | 0.0998 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.68 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
