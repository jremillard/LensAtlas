# Miniature camera lens, 5 elements, 4.63 mm, f/3

- lens: US8649112B2/embodiment-6
- source: US8649112B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 3
- half_field_deg: 29.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 4.63 mm at f/3, with a half field of 29.9
degrees.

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
- Half field: 29.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.41637 | 0.585 | 1.544 / 55.9 | element 1, asphere |
| 2 | -49.8227 | 0.016 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 2.7459 | 0.29 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.34171 | 0.63 | air | asphere |
| 6 | -6.0876 | 0.308 | 1.64 / 23.3 | element 3, asphere |
| 7 | -12.4852 | 0.124 | air | asphere |
| 8 | -1.15869 | 0.36 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.17386 | 0.05 | air | asphere |
| 10 | 136.8662 | 1.045 | 1.544 / 55.9 | element 5, asphere |
| 11 | -90.4795 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.957 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.3524 | 2.57937E-01 | -2.78691E-01 | 2.87085E-01 | -2.51859E-01 | 8.49123E-02 | -1.73692E-02 |
| 2 | -4.53506 | -1.44464E-02 | 1.80072E-02 | -1.25735E-01 | 1.08364E-01 | 3.96427E-02 | -1.28206E-01 |
| 4 | -1.12147 | -2.45589E-02 | 1.17899E-01 | -5.42756E-02 | -8.50934E-02 | 3.94072E-01 | -2.56665E-01 |
| 5 | -1.48601 | 4.26721E-02 | 9.02253E-02 | 1.31383E-01 | -1.43994E-01 | 2.94559E-01 | 1.12872E-01 |
| 6 | 18.7205 | -2.26312E-01 | -1.97995E-01 | 2.06633E-01 | -2.00674E-01 | -3.85072E-01 | 0 |
| 7 | 28.3866 | -1.49609E-01 | -4.76475E-02 | 7.71831E-02 | -7.97931E-02 | 3.37984E-02 | 0 |
| 8 | -0.300773 | 2.42969E-01 | 9.73538E-02 | -2.40319E-01 | 2.89683E-01 | -1.66784E-01 | 3.73903E-02 |
| 9 | -3.09257 | -3.78169E-02 | 1.57643E-01 | -1.18411E-01 | 6.10869E-02 | -2.03416E-02 | 2.75628E-03 |
| 10 | 1 | -3.27012E-02 | -9.86148E-03 | 9.12201E-03 | -1.02595E-03 | -2.10498E-04 | 2.96752E-05 |
| 11 | -1 | -6.09118E-02 | 1.31322E-02 | -5.20752E-03 | 1.26199E-03 | -1.95956E-04 | 1.29172E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -18.92 | mm | 0.151 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 16.97 | mm | 0.136 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 100.26 | mm | 0.802 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
