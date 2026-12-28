# Miniature camera lens, 3 elements, 4.37 mm, f/2.85

- lens: US8462449B2/embodiment-1
- source: US8462449B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.37
- f_number: 2.85
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 4.37 mm at f/2.85, with a half field of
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
| 1 | infinity | -0.134 | air | stop |
| 2 | 1.80792 | 0.657 | 1.544 / 55.9 | element 1, asphere |
| 3 | 53.9695 | 0.746 | air | asphere |
| 4 | -0.55364 | 0.285 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.87864 | 0.073 | air | asphere |
| 6 | 2.69835 | 2.31 | 1.535 / 56.3 | element 3, asphere |
| 7 | -18.0719 | 0.6 | air | asphere |
| 8 | infinity | 0.7 | 1.517 / 64.2 |  |
| 9 | infinity | 0.712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -9.25079 | 1.61459E-01 | -1.8501E-01 | 1.17771E-01 | -1.28998E-01 | 1.87062E-02 |
| 3 | 0 | -7.80223E-02 | -2.04375E-01 | 2.11598E-01 | -1.64901E-01 | 0 |
| 4 | -1.21057 | 8.57517E-02 | -6.22454E-02 | 3.89978E-01 | -9.94783E-02 | -1.95944E-01 |
| 5 | -1.36572 | -4.87802E-02 | 3.15433E-01 | -7.47962E-02 | 4.00796E-02 | -3.80479E-02 |
| 6 | -40.9976 | -1.1862E-02 | 5.08726E-03 | -1.49233E-03 | 2.9341E-04 | -2.44457E-05 |
| 7 | -1 | -1.56659E-02 | 5.45353E-04 | 1.19807E-04 | -3.9906E-05 | 2.45702E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.37 | mm | 0.0175 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.42 | mm | 0.0274 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.58 | mm | 0.0286 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.57 | mm | 0.0366 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
