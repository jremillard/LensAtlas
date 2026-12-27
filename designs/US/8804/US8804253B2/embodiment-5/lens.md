# Miniature camera lens, 5 elements, 3.78 mm, f/2.6

- lens: US8804253B2/embodiment-5
- source: US8804253B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.78
- f_number: 2.6
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 3.78 mm at f/2.6, with a half field of 36.1
degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.082 | air | stop |
| 2 | 1.73786 | 0.581 | 1.535 / 56.3 | element 1, asphere |
| 3 | -6.9134 | 0.12 | air | asphere |
| 4 | -3.9728 | 0.27 | 1.634 / 23.8 | element 2, asphere |
| 5 | 8.6144 | 0.225 | air | asphere |
| 6 | 2.80626 | 0.286 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.921 | 0.509 | air | asphere |
| 8 | 15.674 | 0.637 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.75392 | 0.258 | air | asphere |
| 10 | 3.6027 | 0.606 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.17886 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.670197 | -1.06725E-02 | -4.16175E-02 | -9.02852E-03 | -1.05101E-02 | -1.00772E-01 | 0 |
| 3 | -1 | -1.51114E-02 | -1.2035E-01 | -4.89283E-02 | 8.78696E-02 | -7.88191E-02 | 0 |
| 4 | -2.68806 | 1.72078E-01 | -2.40402E-01 | 1.36533E-01 | -5.44906E-02 | 6.3616E-02 | 0 |
| 5 | -1 | 1.08511E-01 | -3.56692E-02 | -6.14849E-02 | 3.34638E-02 | -1.171E-02 | 0 |
| 6 | -2.31563 | -2.35188E-01 | 1.85714E-01 | -2.1786E-01 | 1.30123E-01 | -6.08407E-02 | 0 |
| 7 | -15 | -1.31673E-01 | 3.52299E-02 | 2.1061E-02 | -5.78635E-02 | 1.818E-02 | 1.9596E-02 |
| 8 | -1 | 2.87588E-02 | -1.38406E-02 | -8.1229E-02 | 1.0732E-01 | -6.21122E-02 | 1.30017E-02 |
| 9 | -10 | -1.65145E-02 | -1.86529E-03 | 1.29634E-03 | 6.45625E-03 | -3.1967E-03 | 2.65673E-04 |
| 10 | -1 | -2.87781E-01 | 4.99728E-02 | 2.22967E-02 | -6.09795E-03 | 6.40792E-05 | -3.20018E-05 |
| 11 | -3.87902 | -1.49626E-01 | 6.77456E-02 | -2.33847E-02 | 5.13285E-03 | -6.44227E-04 | 3.44618E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0151 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.25 | mm | 0.034 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 57.28 | mm | 0.458 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.36 | mm | 0.0349 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.59 | mm | 0.0287 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element5` (calculated -3.5878). The patent means something else, or the number was misread.
