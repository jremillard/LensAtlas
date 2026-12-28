# Miniature camera lens, 5 elements, 3.93 mm, f/2.25

- lens: US8488259B2/embodiment-3
- source: US8488259B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 2.25
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.93 mm at f/2.25, with a
half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.63125 | 0.599 | 1.544 / 55.9 | element 1, asphere |
| 2 | -22.086 | -0.011 | air | asphere |
| 3 | infinity | 0.082 | air | stop |
| 4 | -8.4878 | 0.26 | 1.634 / 23.8 | element 2, asphere |
| 5 | 8.1761 | 0.055 | air | asphere |
| 6 | infinity | 0.367 | air |  |
| 7 | -26.6794 | 0.296 | 1.634 / 23.8 | element 3, asphere |
| 8 | 11.1687 | -0.06 | air | asphere |
| 9 | infinity | 0.251 | air |  |
| 10 | -2.9649 | 1.07 | 1.544 / 55.9 | element 4, asphere |
| 11 | -0.71345 | -0.72 | air | asphere |
| 12 | infinity | 0.893 | air |  |
| 13 | -6.048 | 0.38 | 1.53 / 55.8 | element 5, asphere |
| 14 | 0.97011 | 0.7 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.633 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.84959 | 2.21378E-01 | -2.17744E-01 | 2.17989E-01 | -1.622E-01 | 4.67578E-02 | -1.7531E-02 |
| 2 | -36.916 | -9.8154E-03 | 6.35501E-02 | -2.73477E-01 | 4.14558E-01 | -3.5364E-01 | 1.17914E-01 |
| 4 | -13.8301 | 3.20754E-02 | -3.39326E-03 | 2.82456E-01 | -9.86176E-01 | 1.4067E+00 | -6.97772E-01 |
| 5 | -77.5471 | 2.16132E-02 | -5.6182E-02 | 2.49286E-01 | -4.94724E-01 | 4.62753E-01 | -1.6352E-01 |
| 7 | 0.0000000000000105096 | -2.85368E-01 | -2.03409E-01 | 3.04297E-01 | -4.63269E-01 | 3.10329E-01 | 0 |
| 8 | -0.000000000000000144693 | -1.5052E-01 | -1.00506E-01 | 1.46708E-01 | -4.8144E-02 | 1.36827E-02 | 0 |
| 10 | 4.03346 | 3.27071E-02 | 9.14137E-02 | -2.1588E-01 | 2.92429E-01 | -1.7081E-01 | 3.763E-02 |
| 11 | -3.4242 | -1.71403E-01 | 1.62923E-01 | -1.32312E-01 | 6.97642E-02 | -1.45909E-02 | 5.99707E-04 |
| 13 | -209.657 | -2.90691E-02 | -2.7157E-02 | 1.24777E-02 | -9.82661E-04 | -1.60771E-04 | 1.9995E-05 |
| 14 | -8.36861 | -6.8026E-02 | 2.03467E-02 | -6.93061E-03 | 1.62716E-03 | -2.13614E-04 | 1.16994E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.82 | mm | 0.0226 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.53 | mm | 0.0522 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.38 | mm | 0.099 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.55 | mm | 0.0124 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
