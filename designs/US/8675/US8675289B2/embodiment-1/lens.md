# Miniature camera lens, 5 elements, 2.91 mm, f/2.2

- lens: US8675289B2/embodiment-1
- source: US8675289B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.91
- f_number: 2.2
- half_field_deg: 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.91 mm at f/2.2, with a
half field of 37.8 degrees.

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
- Half field: 37.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.138 | air | stop |
| 2 | 1.39656 | 0.424 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.4924 | 0.186 | air | asphere |
| 4 | 5.2616 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.89936 | 0.111 | air | asphere |
| 6 | 10.7709 | 0.439 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.47712 | 0.362 | air | asphere |
| 8 | -0.59072 | 0.26 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.79137 | 0.068 | air | asphere |
| 10 | 1.98857 | 0.91 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.30021 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.199 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.186826 | -6.4505E-03 | 8.6793E-02 | -3.88475E-01 | 7.99259E-01 | -1.10184E+00 | 8.55184E-02 | 0 |
| 3 | 16.5184 | -1.78855E-01 | 1.06317E-01 | -4.07282E-01 | -1.69731E-01 | 2.45857E-02 | -1.22676E-01 | 0 |
| 4 | -66.959 | -5.4523E-01 | 6.90632E-01 | -1.69563E+00 | 1.18784E+00 | -4.66058E-02 | 7.84948E-02 | 0 |
| 5 | -16.5136 | -2.73597E-01 | 3.77405E-01 | -5.27142E-01 | 6.10106E-02 | -3.73841E-02 | 1.5283E-02 | 0 |
| 6 | -78.7999 | -1.99372E-01 | 5.67877E-02 | 5.70555E-01 | -3.82549E-01 | -1.70491E+00 | 2.94968E+00 | -1.818E+00 |
| 7 | 1.37305 | 5.78712E-03 | -7.34593E-03 | 1.1399E-01 | 6.62557E-01 | -5.25303E-01 | -2.83927E-05 | 0 |
| 8 | -2.41951 | 9.10317E-02 | -7.80031E-01 | 1.39546E+00 | -1.17401E+00 | 1.89653E-01 | 4.02431E-01 | -4.23905E-01 |
| 9 | -0.712133 | 4.06938E-01 | -3.68698E-01 | 1.27351E-01 | 2.16695E-01 | -1.22077E-01 | -1.53401E-01 | 1.28551E-01 |
| 10 | -20.289 | -2.30571E-01 | 9.09053E-02 | -5.07597E-02 | 1.3432E-02 | 5.9095E-03 | -3.18694E-04 | -7.25606E-04 |
| 11 | -7.17058 | -8.37357E-02 | 3.99842E-02 | -1.969E-02 | 5.76265E-03 | -9.74145E-04 | 7.55284E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.91 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.78 | mm | 0.0382 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.42 | mm | 0.0194 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.37 | mm | 0.059 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.92 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
