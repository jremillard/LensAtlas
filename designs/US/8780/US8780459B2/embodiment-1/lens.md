# Wide-angle lens, 5 elements, 2.85 mm, f/2.45

- lens: US8780459B2/embodiment-1
- source: US8780459B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 2.45
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd from the patent "Optical imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 2.85 mm at f/2.45, with a half field of 45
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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.024 | air | stop |
| 2 | 2.2 | 0.55 | 1.544 / 55.9 | element 1, asphere |
| 3 | -9.882 | 0.129 | air | asphere |
| 4 | -5.9 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | -4.792 | 0.23 | air | asphere |
| 6 | -2.361 | 0.25 | 1.64 / 23.3 | element 3, asphere |
| 7 | -100 | 0.14 | air | asphere |
| 8 | -1.956 | 0.625 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.67 | 0.064 | air | asphere |
| 10 | 1.465 | 0.423 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.613 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.584 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -19.694 | 1.8353E-01 | -5.247E-01 | 7.3535E-01 | -7.291E-01 | -7.6097E-01 | -7.894E-02 |
| 3 | -1 | -2.4292E-01 | -5.3665E-01 | 4.4554E-01 | -8.4312E-01 | 6.4492E-01 | 1.4822E-01 |
| 4 | -1 | -1.901E-01 | -7.3047E-01 | 6.9551E-02 | -3.1647E-01 | 1.4966E+00 | -3.0125E-01 |
| 5 | -1 | -5.184E-03 | -4.9576E-01 | 1.6392E-01 | 2.9048E-01 | -1.9659E-01 | 2.0449E-02 |
| 6 | -15.997 | -3.365E-01 | -3.1143E-01 | 7.0364E-01 | -3.3789E-01 | 6.3316E-02 | 0 |
| 7 | -50 | -7.3805E-02 | -5.5897E-02 | 1.0189E-01 | -1.0439E-01 | 2.8358E-02 | 0 |
| 8 | 1.9123 | 2.8059E-01 | 3.0451E-02 | -2.8081E-01 | 2.8123E-01 | -1.18E-01 | 2.1654E-02 |
| 9 | -2.9559 | -2.3256E-01 | 2.0238E-01 | -1.1726E-01 | 9.2478E-02 | 3.9798E-03 | -1.5792E-02 |
| 10 | -7.4726 | -6.2968E-02 | -1.128E-02 | 8.721E-03 | -9.1544E-04 | -8.11E-05 | 1.3513E-05 |
| 11 | -4.3674 | -8.1288E-02 | 2.4765E-02 | -8.173E-03 | 2.019E-03 | -3.0828E-04 | 2.0207E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 36.78 | mm | 0.294 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.78 | mm | 0.0302 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.35 | mm | 0.0188 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
