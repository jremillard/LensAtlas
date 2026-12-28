# Miniature camera lens, 4 elements, 3.87 mm, f/2.8

- lens: US8982483B2/embodiment-7
- source: US8982483B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.8
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 3.87 mm at f/2.8, with a
half field of 35.8 degrees.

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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.83306 | 0.469 | 1.544 / 55.9 | element 1, asphere |
| 2 | -8.4836 | -0.002 | air | asphere |
| 3 | infinity | 0.201 | air | stop |
| 4 | -2.83162 | 0.273 | 1.64 / 23.3 | element 2, asphere |
| 5 | -11.9589 | 0.973 | air | asphere |
| 6 | 18.6247 | 1.021 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.08908 | 0.341 | air | asphere |
| 8 | -0.81176 | 0.325 | 1.53 / 55.8 | element 4, asphere |
| 9 | -16.0411 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.46177 | 3.62995E-03 | -2.598E-02 | -1.02655E-02 | -3.51406E-02 | -1.02209E-01 |
| 2 | 34.6612 | -1.74871E-02 | -6.32788E-02 | -6.02635E-02 | 1.74141E-02 | -7.19969E-03 |
| 4 | 3.63166 | 1.65721E-01 | -4.06903E-02 | -1.94399E-01 | 2.50276E-01 | 1.26896E-06 |
| 5 | 139.508 | 1.85233E-01 | -7.91308E-02 | 2.06423E-02 | 2.0735E-02 | 8.77957E-03 |
| 6 | -1.01933 | -7.17046E-02 | 6.65184E-03 | 4.34022E-03 | -4.32816E-03 | -7.86337E-04 |
| 7 | -0.908151 | 1.96214E-02 | -2.11869E-02 | 2.68914E-02 | -8.23457E-03 | 1.44737E-03 |
| 8 | -1.21844 | 6.75304E-02 | -1.44937E-02 | 7.19694E-03 | -7.59403E-04 | -6.23058E-05 |
| 9 | -1 | 1.31295E-02 | -9.84644E-03 | 1.04724E-03 | -5.31026E-05 | 3.334E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.82 | mm | 0.0226 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.87 | mm | 0.047 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.98 | mm | 0.0158 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.63 | mm | 0.013 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
