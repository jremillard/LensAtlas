# Miniature camera lens, 5 elements, 4.86 mm, f/2.61

- lens: US8345358B2/embodiment-8
- source: US8345358B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.86
- f_number: 2.61
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image-capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.86 mm at f/2.61, with a
half field of 35.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.7086 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.41788 | 1.462 | air | asphere |
| 3 | 4.7016 | 2.62 | 1.634 / 23.8 | element 2, asphere |
| 4 | 11.2616 | 0.106 | air | asphere |
| 5 | infinity | -0.005 | air | stop |
| 6 | 7.1084 | 2.8 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.6949 | -0.331 | air | asphere |
| 8 | infinity | 0.431 | air |  |
| 9 | -3.1687 | 0.311 | 1.65 / 21.4 | element 4, asphere |
| 10 | -33.3333 | 1.571 | air | asphere |
| 11 | 14.3309 | 2.628 | 1.544 / 55.9 | element 5, asphere |
| 12 | -4.8949 | 4 | air | asphere |
| 13 | infinity | 0.3 | 1.516 / 64.1 |  |
| 14 | infinity | 3.132 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1.44609 | -8.28025E-03 | 4.52513E-04 | -1.17873E-05 | 0 | 0 |
| 2 | -0.798147 | -7.46351E-04 | -1.33111E-03 | 9.57534E-05 | 2.42391E-05 | -1.32131E-07 |
| 3 | 2.5692 | -5.04799E-04 | -4.36487E-04 | 1.8828E-04 | -2.01837E-05 | 0 |
| 4 | -13.7213 | -1.63217E-02 | 4.3437E-03 | 3.33208E-03 | -9.92868E-04 | -2.24496E-11 |
| 6 | -83.9368 | 4.89906E-03 | -6.17631E-03 | 7.36202E-03 | -1.71591E-03 | -2.24698E-11 |
| 7 | -5.24268 | 9.007E-03 | -1.06589E-02 | 1.04105E-03 | -6.59139E-05 | -1.15313E-06 |
| 9 | -9.39193 | 8.56411E-03 | -1.39125E-02 | 1.77615E-03 | -2.11608E-04 | -2.3193E-11 |
| 10 | -98.459 | 8.76857E-03 | -7.41694E-03 | 1.77298E-03 | -2.23783E-04 | 1.3174E-05 |
| 11 | -40.3579 | 1.84151E-03 | -2.00081E-05 | 2.07772E-05 | -7.94085E-07 | 0 |
| 12 | -2.80514 | -4.39996E-04 | 1.4196E-04 | -2.79232E-06 | 1.06458E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.86 | mm | 0.0194 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.94 | mm | 0.0315 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.02 | mm | 0.0882 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.06 | mm | 0.0325 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.41 | mm | 0.0433 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.04 | mm | 0.0563 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
