# Miniature camera lens, 5 elements, 2.98 mm, f/1.85

- lens: US8717687B2/embodiment-8
- source: US8717687B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 1.85
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.98 mm at f/1.85, with a half field of
37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.68871 | 0.455 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.5045 | 0.235 | air | asphere |
| 4 | 2.90221 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.47602 | 0.107 | air | asphere |
| 6 | 1.86285 | 0.458 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.4223 | 0.1 | air | asphere |
| 8 | infinity | 0.208 | air |  |
| 9 | -100 | 0.59 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.63606 | 0.108 | air | asphere |
| 11 | -5.7183 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 12 | 0.70571 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.466 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.559907 | -4.44885E-02 | 1.60396E-01 | -5.55924E-01 | 6.68507E-01 | -8.34414E-02 | -4.06262E-01 | 8.3605E-04 |
| 3 | 2.15122 | -1.33603E-01 | -6.24083E-02 | 1.37157E-01 | -7.5545E-01 | 7.66066E-01 | -2.75276E-01 | -8.59993E-02 |
| 4 | -34.9714 | -3.56266E-01 | 2.30232E-02 | -4.36882E-01 | 6.55596E-01 | -1.41765E+00 | 1.21633E+00 | 4.48387E-03 |
| 5 | -9.4019 | -2.1945E-01 | 1.50838E-01 | -3.34141E-01 | 2.20604E-01 | -2.30381E-02 | -6.08169E-02 | 4.32596E-02 |
| 6 | -18.4086 | 1.2644E-01 | -1.09213E-01 | 9.56915E-02 | -7.01806E-02 | -1.24315E-02 | 4.5258E-02 | -3.53355E-02 |
| 7 | 19.6492 | -1.94658E-01 | 4.04907E-01 | -6.83638E-01 | 5.40279E-01 | -2.98941E-02 | -2.2037E-01 | 8.54483E-02 |
| 9 | -50 | -2.41034E-01 | 5.59103E-01 | -5.42483E-01 | 2.24906E-01 | -2.36051E-02 | -7.14655E-03 | -1.46717E-03 |
| 10 | -3.84806 | -1.70728E-01 | 2.67588E-01 | -2.43507E-02 | -4.02488E-02 | 7.79663E-03 | 5.06528E-04 | -1.24467E-04 |
| 11 | -87.9617 | -5.21957E-03 | -8.0749E-02 | 4.99541E-02 | -1.23464E-02 | 3.99924E-03 | -1.13683E-03 | 7.66664E-05 |
| 12 | -6.65457 | -9.82244E-02 | 3.71475E-02 | -1.32978E-02 | 2.81555E-03 | -3.3128E-04 | 1.24456E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.04 | mm | 0.0403 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.99 | mm | 0.0399 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.17 | mm | 0.00936 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.14 | mm | 0.00912 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
