# Miniature camera lens, 6 elements, 5.67 mm, f/2.5

- lens: US9726857B2/embodiment-3
- source: US9726857B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.67
- f_number: 2.5
- half_field_deg: 21.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 5.67 mm at f/2.5, with a half field of 21.8 degrees.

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
- Half field: 21.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.974 | 0.344 | 1.544 / 55.9 | element 1, asphere |
| 2 | -27.592 | 0.38 | air | asphere |
| 3 | infinity | -0.33 | air | stop |
| 4 | 2.107 | 0.737 | 1.544 / 55.9 | element 2, asphere |
| 5 | -5.262 | 0.05 | air | asphere |
| 6 | -6.617 | 0.604 | 1.639 / 23.5 | element 3, asphere |
| 7 | 4.726 | 0.261 | air | asphere |
| 8 | -4.599 | 0.25 | 1.544 / 55.9 | element 4, asphere |
| 9 | 9.785 | 0.912 | air | asphere |
| 10 | -7.411 | 1.07 | 1.544 / 55.9 | element 5, asphere |
| 11 | -2.059 | 0.611 | air | asphere |
| 12 | 29.111 | 0.3 | 1.544 / 55.9 | element 6, asphere |
| 13 | 2.187 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -79.01 | -6.9006E-03 | -1.0269E-04 | 2.325E-03 | 2.5859E-04 | -5.5756E-05 | 0 |
| 2 | 0.91739 | -8.0306E-03 | 7.3759E-03 | 5.912E-04 | 5.0612E-04 | 2.3478E-04 | 0 |
| 4 | -0.14014 | 2.0317E-02 | 5.9327E-03 | -2.0822E-02 | 1.8982E-02 | -6.3485E-03 | 0 |
| 5 | 13.679 | 6.9432E-02 | -1.5595E-01 | 2.3155E-01 | -1.5381E-01 | 3.7747E-02 | 0 |
| 6 | -69.708 | 4.534E-02 | -1.6152E-01 | 3.0045E-01 | -2.2475E-01 | 5.9297E-02 | 0 |
| 7 | 2.123 | 4.3292E-03 | 6.0184E-02 | -1.9558E-01 | 5.0799E-01 | -3.0524E-01 | 0 |
| 8 | 19.204 | 8.2676E-02 | -2.4804E-02 | 4.0809E-02 | 2.5453E-01 | -1.9722E-01 | 0 |
| 9 | 77.817 | 9.6455E-02 | -1.3812E-02 | -9.0362E-03 | 1.1899E-01 | -9.747E-02 | 0 |
| 10 | 28.897 | -1.7245E-02 | -3.4418E-02 | 1.108E-02 | -3.0037E-03 | 4.0209E-03 | 0 |
| 11 | -0.72997 | -5.6433E-04 | -4.303E-02 | 2.5351E-02 | -9.095E-03 | 1.6533E-03 | 0 |
| 12 | 52.877 | -1.9217E-01 | 3.6571E-02 | 1.4E-02 | -6.2321E-03 | 6.753E-04 | 0 |
| 13 | -0.35067 | -2.4131E-01 | 9.6363E-02 | -3.2234E-02 | 7.8495E-03 | -1.1766E-03 | 7.6075E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.67 | mm | 0.0227 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.41 | mm | 0.0913 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.87 | mm | 0.023 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.23 | mm | 0.0338 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.71 | mm | 0.0457 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.89 | mm | 0.0391 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
