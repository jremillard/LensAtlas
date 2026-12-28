# Miniature camera lens, 5 elements, 2.59 mm, f/2.15

- lens: US9557535B1/embodiment-1
- source: US9557535B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.59
- f_number: 2.15
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system,
image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.59 mm at f/2.15, with a half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.237 | 0.219 | 1.544 / 55.9 | element 1, asphere |
| 2 | -6.861 | 0.108 | air | asphere |
| 3 | infinity | -0.066 | air | stop |
| 4 | 2.526 | 0.337 | 1.544 / 55.9 | element 2, asphere |
| 5 | 5.013 | 0.296 | air | asphere |
| 6 | -12.949 | 0.293 | 1.661 / 20.4 | element 3, asphere |
| 7 | 3.312 | 0.082 | air | asphere |
| 8 | 6.808 | 1.074 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.719 | 0.236 | air | asphere |
| 10 | -82.424 | 0.362 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.744 | 0.5 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.4755 | -4.1211E-02 | 2.2556E-01 | 3.2147E-01 | -1.4588E+00 | 2.1388E+00 | -1.1471E+00 | 0 |
| 2 | -67.452 | 1.7877E-01 | 5.13E-01 | -1.3209E+00 | 2.1531E+00 | -8.7316E-01 | 0 | 0 |
| 4 | -22.326 | 3.3655E-01 | 1.1905E-01 | -1.5355E+00 | 3.1056E+00 | -2.4524E+00 | 5.1145E-02 | 0 |
| 5 | -8.7934 | -3.0379E-01 | 1.9955E-01 | -1.0378E+00 | 1.4617E+00 | -1.0373E+00 | 0 | 0 |
| 6 | -90 | -6.7088E-01 | 5.8627E-01 | -1.9334E+00 | 2.8902E+00 | -1.0826E+00 | 0 | 0 |
| 7 | -90 | -1.9193E-01 | -1.7601E-01 | 7.0522E-01 | -7.7287E-01 | 3.6604E-01 | 0 | 0 |
| 8 | 12.827 | -7.1742E-02 | 2.23E-01 | -7.5122E-01 | 1.9048E+00 | -2.5684E+00 | 1.7185E+00 | -4.6184E-01 |
| 9 | -4.0309 | -3.5635E-01 | 6.2932E-01 | -8.2726E-01 | 7.482E-01 | -3.2137E-01 | 4.9436E-02 | 0 |
| 10 | -34.022 | -2.0525E-01 | 1.3007E-02 | 9.0929E-02 | -7.4602E-02 | 2.5136E-02 | -1.5826E-03 | -5.0519E-04 |
| 11 | -5.0057 | -1.7029E-01 | 1.094E-01 | -5.2125E-02 | 1.4621E-02 | -2.2362E-03 | 1.3132E-04 | 3.792E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.59 | mm | 0.0104 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.04 | mm | 0.0483 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.93 | mm | 0.0714 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.96 | mm | 0.0317 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.26 | mm | 0.0101 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.38 | mm | 0.011 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
