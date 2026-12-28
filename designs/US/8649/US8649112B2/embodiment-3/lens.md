# Miniature camera lens, 5 elements, 4.58 mm, f/2.8

- lens: US8649112B2/embodiment-3
- source: US8649112B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.58
- f_number: 2.8
- half_field_deg: 29.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 4.58 mm at f/2.8, with a half field of 29.9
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
| 1 | 1.41134 | 0.684 | 1.603 / 60.6 | element 1, asphere |
| 2 | 11.5899 | 0.048 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 4.3894 | 0.306 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.85789 | 0.529 | air | asphere |
| 6 | -4.2115 | 0.36 | 1.64 / 23.3 | element 3, asphere |
| 7 | -5.2636 | 0.12 | air | asphere |
| 8 | -1.17522 | 0.28 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.42458 | 0.05 | air | asphere |
| 10 | 15.0241 | 1.4 | 1.535 / 56.3 | element 5, asphere |
| 11 | -93.633 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.466 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.25828 | 2.63734E-01 | -2.59359E-01 | 2.9346E-01 | -2.61429E-01 | 1.2683E-01 | -2.07054E-02 |
| 2 | -10 | -4.1355E-02 | 4.10118E-02 | -5.06806E-02 | 8.81505E-02 | 4.9927E-02 | -1.28206E-01 |
| 4 | -0.325286 | -2.2562E-02 | 1.12745E-01 | 5.89988E-02 | -1.51751E-01 | 3.94072E-01 | -2.56665E-01 |
| 5 | -1 | 5.82522E-02 | 1.15136E-01 | 3.55626E-02 | 3.96682E-02 | 2.94559E-01 | 1.12872E-01 |
| 6 | -3.46083 | -1.77495E-01 | -2.67854E-01 | 3.02728E-01 | -2.71307E-01 | -3.92566E-01 | 0 |
| 7 | -11.7939 | -1.11976E-01 | -6.22061E-02 | 7.5951E-02 | -7.19154E-02 | 3.74298E-02 | 0 |
| 8 | -0.296772 | 2.36848E-01 | 9.7264E-02 | -2.40008E-01 | 2.89649E-01 | -1.6625E-01 | 3.73959E-02 |
| 9 | -6.08398 | -4.08674E-02 | 1.54135E-01 | -1.19623E-01 | 6.08073E-02 | -2.03556E-02 | 2.93456E-03 |
| 10 | -1 | -3.46434E-02 | -1.00395E-02 | 9.30729E-03 | -9.9121E-04 | -2.05353E-04 | 1.434E-05 |
| 11 | -1 | -3.94984E-02 | 1.09812E-02 | -5.84422E-03 | 1.38137E-03 | -1.75441E-04 | 9.59097E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.58 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.28 | mm | 0.0422 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -38.01 | mm | 0.304 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.42 | mm | 0.163 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 24.33 | mm | 0.195 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
