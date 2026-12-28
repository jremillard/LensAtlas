# Miniature camera lens, 6 elements, 4.571 mm, f/1.8

- lens: US9606326B2/embodiment-3
- source: US9606326B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.571
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.571 mm at
f/1.8, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0849 | air | stop |
| 2 | 2.5793 | 0.6055 | 1.565 / 58 | element 1, asphere |
| 3 | 7.7349 | 0.5564 | air | asphere |
| 4 | 5.5563 | 0.2534 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.8883 | 0.2687 | air | asphere |
| 6 | 7.7287 | 0.5371 | 1.565 / 58 | element 3, asphere |
| 7 | -22.865 | 0.6799 | air | asphere |
| 8 | -4.6625 | 0.743 | 1.565 / 58 | element 4, asphere |
| 9 | -1.9625 | 0.05 | air | asphere |
| 10 | 2.4146 | 0.4643 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.7825 | 0.7991 | air | asphere |
| 12 | 2.0782 | 0.397 | 1.565 / 54.5 | element 6, asphere |
| 13 | 1.3663 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4431 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.196533 | 4.02643E-03 | 2.33677E-03 | -4.08952E-04 | 2.39995E-04 | 0 | 0 |
| 3 | -50 | 1.01346E-02 | -2.97144E-03 | 9.68127E-04 | -3.26728E-04 | 0 | 0 |
| 4 | -19.775218 | -7.12842E-02 | 1.97598E-02 | -6.82133E-03 | 7.49214E-04 | 0 | 0 |
| 5 | 1.561681 | -9.42867E-02 | 2.90022E-02 | -8.97945E-03 | 1.0291E-03 | 0 | 0 |
| 6 | -0.645552 | -2.5992E-02 | 1.15767E-03 | -3.03955E-04 | -6.12846E-04 | 0 | 0 |
| 7 | -10.087519 | -2.49073E-02 | -2.65177E-05 | 3.59591E-04 | -4.70556E-04 | 0 | 0 |
| 8 | -12.651135 | -2.97957E-02 | 1.62635E-03 | 5.92979E-04 | -1.40451E-05 | 3.59732E-05 | -3.20303E-06 |
| 9 | -1.071704 | -5.02971E-03 | -1.65609E-04 | -3.52584E-04 | 1.88628E-04 | 5.93457E-07 | -1.15153E-07 |
| 10 | -1.802359 | -3.21911E-02 | 1.88532E-03 | 1.42533E-04 | -1.6138E-04 | 4.8416E-06 | -2.68869E-07 |
| 11 | -2.574175 | -2.24849E-02 | 6.07302E-04 | -3.45323E-05 | -6.02912E-06 | -1.08511E-07 | -9.4293E-09 |
| 12 | -11.604089 | -4.55339E-02 | 3.49582E-03 | -3.18085E-05 | -2.61111E-05 | 0 | 0 |
| 13 | -5.450052 | -2.71208E-02 | 1.10653E-03 | 4.77116E-05 | -1.01928E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5708 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.5704 | mm | 0.0526 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.6138 | mm | 0.0769 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.2886 | mm | 0.0823 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.456 | mm | 0.0436 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -16.0092 | mm | 0.128 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.8398 | mm | 0.0707 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
