# Miniature camera lens, 5 elements, 7.22 mm, f/1.72

- lens: US9341820B2/embodiment-8
- source: US9341820B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.22
- f_number: 1.72
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 7.22 mm at f/1.72, with a half field of 21 degrees.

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
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.029 | air | stop |
| 2 | 4.493 | 2.013 | 1.542 / 62.9 | element 1, asphere |
| 3 | -20.23 | 0.488 | air | asphere |
| 4 | -2.882 | 0.35 | 1.633 / 23.4 | element 2, asphere |
| 5 | 7.207 | 0.266 | air | asphere |
| 6 | 2.474 | 0.47 | 1.633 / 23.4 | element 3, asphere |
| 7 | 5.143 | 0.1 | air | asphere |
| 8 | 2.355 | 1.717 | 1.544 / 55.9 | element 4, asphere |
| 9 | 8.498 | 0.902 | air | asphere |
| 10 | 2.841 | 0.45 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.881 | 1.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.98 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5623 | -7.7674E-04 | -5.3943E-04 | 8.7492E-05 | -7.3206E-05 | 1.6833E-05 | -1.6919E-06 | 0 |
| 3 | -50 | 2.3984E-03 | -5.4201E-03 | 4.726E-04 | 3.1413E-05 | -5.711E-06 | 8.1852E-08 | 0 |
| 4 | -9.9074 | -1.1075E-03 | -8.2465E-03 | 2.6725E-03 | -5.429E-04 | 6.9822E-05 | -4.352E-06 | 9.0134E-08 |
| 5 | -50 | -3.4368E-02 | 5.1342E-03 | -6.065E-04 | 9.6271E-06 | 5.114E-06 | 3.7827E-08 | -3.2457E-08 |
| 6 | -0.62393 | -5.2452E-02 | 8.8352E-03 | -1.2967E-03 | 3.2135E-05 | 1.036E-05 | 1.3164E-06 | -2.3721E-07 |
| 7 | 0 | -1.5838E-02 | 5.9195E-03 | -2.6842E-03 | 6.9903E-04 | -9.7991E-05 | 8.8325E-06 | -4.4819E-07 |
| 8 | -6.961 | 1.6857E-02 | 3.151E-03 | -3.2384E-03 | 1.0449E-03 | -1.8259E-04 | 1.8511E-05 | -8.1896E-07 |
| 9 | -19.061 | -3.0451E-04 | 9.1536E-03 | -4.8569E-03 | 1.2483E-03 | -1.8688E-04 | 1.2072E-05 | 6.226E-07 |
| 10 | -11.974 | -5.5201E-02 | -5.3646E-03 | 7.8388E-03 | -2.819E-03 | 3.1394E-04 | 2.8123E-05 | -5.73E-06 |
| 11 | -4.795 | -4.6313E-02 | 4.7433E-03 | 2.6306E-03 | -1.5281E-03 | 3.558E-04 | -3.9329E-05 | 1.6731E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.22 | mm | 0.0289 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.98 | mm | 0.0558 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.21 | mm | 0.0257 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.05 | mm | 0.0564 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.45 | mm | 0.0436 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.53 | mm | 0.1 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
