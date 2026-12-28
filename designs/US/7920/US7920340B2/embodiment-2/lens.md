# Miniature camera lens, 4 elements, 6.59 mm, f/2.85

- lens: US7920340B2/embodiment-2
- source: US7920340B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.59
- f_number: 2.85
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 6.59 mm at f/2.85,
with a half field of 30 degrees.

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
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.319 | air | stop |
| 2 | 1.80904 | 0.934 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.7148 | 0.07 | air | asphere |
| 4 | -6.5381 | 0.399 | 1.608 / 25.6 | element 2, asphere |
| 5 | 5.3197 | 1.036 | air | asphere |
| 6 | -1.95744 | 1.674 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.88643 | 0.543 | air | asphere |
| 8 | 14.402 | 0.73 | 1.53 / 55.8 | element 4, asphere |
| 9 | 3.1634 | 0.78 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.786 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.185763 | 2.62029E-03 | -2.74456E-03 | 6.80837E-03 | -7.98348E-03 | 0 | 0 | 0 |
| 3 | -358.739 | -2.31797E-02 | -1.07309E-02 | 2.94374E-03 | -1.74203E-03 | 0 | 0 | 0 |
| 4 | -170.795 | 6.60629E-03 | -1.43853E-02 | 1.49659E-02 | 7.3343E-04 | 0 | 0 | 0 |
| 5 | 14.7608 | 4.95303E-02 | 3.30239E-03 | -1.16095E-02 | 2.6041E-02 | 0 | 0 | 0 |
| 6 | -1.36276 | -5.4792E-02 | -1.58679E-02 | -5.50328E-03 | 3.54674E-03 | -9.18584E-04 | -2.24921E-04 | 6.81756E-05 |
| 7 | -0.704278 | 9.77416E-03 | -2.87642E-03 | 6.47202E-04 | 5.31299E-05 | 1.76272E-05 | -2.63327E-07 | -1.18913E-06 |
| 8 | -360.327 | -2.15929E-02 | 3.81409E-03 | -1.36033E-04 | -1.34563E-05 | 3.2232E-07 | 1.41414E-07 | -1.14144E-08 |
| 9 | -12.622 | -2.09798E-02 | 2.48696E-03 | -2.46666E-04 | 1.28619E-05 | 4.59302E-07 | -4.2448E-08 | -2.20005E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.59 | mm | 0.0264 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.76 | mm | 0.0381 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.71 | mm | 0.0857 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.83 | mm | 0.0626 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
