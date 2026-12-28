# Miniature camera lens, 5 elements, 2.97 mm, f/2.65

- lens: US8649115B2/embodiment-4
- source: US8649115B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.97
- f_number: 2.65
- half_field_deg: 41.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.97 mm at f/2.65, with a half field
of 41.7 degrees.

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
- Half field: 41.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.166 | 0.344 | 1.53 / 55.8 | element 1, asphere |
| 2 | -2.583 | -0.085 | air | asphere |
| 3 | infinity | 0.409 | air | stop |
| 4 | -3.747 | 0.351 | 1.614 / 25.6 | element 2, asphere |
| 5 | -2.943 | 0.264 | air | asphere |
| 6 | -1.296 | 0.24 | 1.65 / 21.4 | element 3, asphere |
| 7 | -3.277 | 0.083 | air | asphere |
| 8 | -2.683 | 0.71 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.792 | 0.099 | air | asphere |
| 10 | 1.503 | 0.46 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.68 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.516 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.1109 | -1.7147E-01 | -1.9902E-01 | 1.5582E-02 | -5.2896E-01 | 3.3213E-02 | -7.8807E-02 |
| 2 | -16.801 | -2.7682E-01 | -1.6967E-01 | 3.0343E-01 | -4.0272E-01 | -2.9449E-01 | 1.4814E-01 |
| 4 | -50 | -7.5084E-02 | -1.6601E-01 | 5.3524E-01 | -1.1763E+00 | 1.2852E+00 | -3.2517E-01 |
| 5 | -14.462 | 8.5187E-03 | -3.8984E-01 | 3.9267E-01 | -4.9471E-01 | 2.195E-01 | 1.7399E-01 |
| 6 | -3.7187 | -1.4089E-01 | -1.0592E-01 | -9.6012E-02 | 4.9354E-01 | -2.5228E-01 | 0 |
| 7 | -1 | 3.6331E-02 | -8.6213E-02 | 1.4093E-01 | -4.3956E-02 | -5.5455E-03 | 0 |
| 8 | 3.2663 | 1.0412E-01 | 1.1168E-01 | -2.4653E-01 | 2.6697E-01 | -1.3517E-01 | 2.9263E-02 |
| 9 | -3.2874 | -2.0656E-01 | 2.4135E-01 | -1.5405E-01 | 6.4141E-02 | 1.1474E-03 | -4.5556E-03 |
| 10 | -5.2224 | -5.3756E-02 | 1.0123E-02 | -6.887E-04 | -4.2269E-05 | -2.6519E-05 | 6.3502E-06 |
| 11 | -3.683 | -6.4491E-02 | 2.4932E-02 | -8.2017E-03 | 1.742E-03 | -2.2094E-04 | 1.2115E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.97 | mm | 0.0119 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 19.15 | mm | 0.153 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.47 | mm | 0.0278 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.88 | mm | 0.015 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.91 | mm | 0.0233 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
