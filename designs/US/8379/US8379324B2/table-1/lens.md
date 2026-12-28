# Miniature camera lens, 5 elements, 4.14 mm, f/2.4

- lens: US8379324B2/table-1
- source: US8379324B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.14
- f_number: 2.4
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.14 mm at f/2.4, with a half field of
34.5 degrees.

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
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.73603 | 0.631 | 1.544 / 55.9 | element 1, asphere |
| 2 | -18.5096 | 0.038 | air | asphere |
| 3 | infinity | 0.008 | air | stop |
| 4 | 4.0766 | 0.264 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.85267 | 0.602 | air | asphere |
| 6 | -3.812 | 0.287 | 1.634 / 23.8 | element 3, asphere |
| 7 | -47.3934 | 0.252 | air | asphere |
| 8 | 12.9874 | 1.065 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.06534 | 0.51 | air | asphere |
| 10 | -1.06382 | 0.345 | 1.544 / 55.9 | element 5, asphere |
| 11 | -18.4502 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.726016 | 1.73325E-02 | 2.43582E-02 | -4.91007E-02 | 5.50506E-02 | -3.34017E-02 | 5.21552E-03 | 0 |
| 2 | -1 | 8.42251E-03 | 5.18034E-02 | -5.35781E-02 | -6.57263E-02 | 1.19766E-01 | -4.98156E-02 | 0 |
| 4 | -7.50656 | -7.85854E-02 | 1.85765E-01 | -1.89019E-01 | 1.2856E-01 | -1.05664E-01 | 8.44373E-02 | 0 |
| 5 | -1 | -1.02422E-01 | 1.41611E-01 | -8.06089E-02 | 1.82684E-02 | 3.10189E-02 | -5.02247E-04 | 0 |
| 6 | 3 | -2.69651E-01 | 8.93336E-02 | -1.75391E-01 | 1.87723E-01 | -2.52004E-02 | 2.49936E-04 | 0 |
| 7 | -1 | -2.73081E-01 | 1.70993E-01 | -1.28326E-01 | 8.02572E-02 | -3.12027E-03 | -5.82394E-03 | 0 |
| 8 | -1 | -1.39149E-01 | 7.38942E-02 | 9.50584E-03 | -1.9339E-02 | 6.44817E-03 | -7.68452E-04 | 0 |
| 9 | -0.747279 | 9.05801E-02 | -3.22101E-02 | 3.62534E-02 | -1.085E-02 | 1.2083E-03 | -3.4309E-05 | 0 |
| 10 | -2.13568 | 1.15389E-01 | -4.26279E-02 | 7.52812E-03 | -6.83537E-04 | 5.17745E-05 | -3.81357E-06 | 6.92412E-08 |
| 11 | -1 | 3.03435E-02 | -1.60039E-02 | 1.96761E-03 | 1.70253E-05 | -2.00616E-05 | -1.72308E-06 | 4.07827E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.14 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.62 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.56 | mm | 0.0525 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.86 | mm | 0.0149 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.09 | mm | 0.0167 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
