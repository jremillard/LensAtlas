# Miniature camera lens, 3 elements, 3.19 mm, f/2.87

- lens: US8649114B2/embodiment-9
- source: US8649114B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.19
- f_number: 2.87
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging optical lens system".
It has 3 elements and 6 aspheric surfaces. The focal length is 3.19 mm at f/2.87, with a half field
of 31.4 degrees.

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
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.117 | air | stop |
| 2 | 1.196 | 0.532 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.679 | 0.333 | air | asphere |
| 4 | 1.825 | 0.3 | 1.544 / 55.9 | element 2, asphere |
| 5 | 1.633 | 0.351 | air | asphere |
| 6 | -103.287 | 1.292 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.15 | 0.3 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.342 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.69622 | -3.4004E-02 | 6.2968E-02 | -3.7176E-01 | 2.0722E-01 | -5.7888E-01 | -5.6824E-01 |
| 3 | -10.303 | -1.8021E-01 | -8.5659E-02 | -8.3341E-01 | 1.9143E-01 | 5.3004E-01 | -3.7201E-01 |
| 4 | -19.677 | -7.6439E-02 | -9.9716E-03 | -1.2383E+00 | -7.5795E-02 | -2.8875E-01 | -2.0166E+00 |
| 5 | -14.167 | 6.2379E-02 | 1.5491E-02 | -3.0661E-01 | 2.3196E-01 | 2.928E-01 | -1.2022E-01 |
| 6 | -1 | -2.9523E-01 | 2.6105E-02 | 8.9417E-03 | -2.7188E-02 | 1.0434E-01 | 7.0009E-02 |
| 7 | 4.8843 | -9.1846E-02 | 3.27E-03 | -2.6566E-03 | 5.9963E-04 | -1.0006E-04 | -1.0419E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.19 | mm | 0.0128 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.03 | mm | 0.0242 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -63.38 | mm | 0.507 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.98 | mm | 0.0718 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
