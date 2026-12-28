# Miniature camera lens, 6 elements, 3.71 mm, f/2.15

- lens: US9235027B2/embodiment-4
- source: US9235027B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2.15
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.71 mm at f/2.15, with a
half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.604 | 0.509 | 1.553 / 56.5 | element 1, asphere |
| 2 | 20.208 | 0 | air | asphere |
| 3 | infinity | 0.168 | air | stop |
| 4 | -98.77 | 0.22 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.604 | 0.359 | air | asphere |
| 6 | 154.876 | 0.594 | 1.553 / 56.5 | element 3, asphere |
| 7 | -2.938 | 0.326 | air | asphere |
| 8 | -0.755 | 0.288 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.142 | 0.033 | air | asphere |
| 10 | 1.298 | 0.419 | 1.553 / 56.5 | element 5, asphere |
| 11 | 3.873 | 0.566 | air | asphere |
| 12 | -3.146 | 0.28 | 1.553 / 56.5 | element 6, asphere |
| 13 | 5.794 | 0.4 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.365 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.22864 | -4.5632E-03 | 1.2839E-02 | -5.8135E-02 | 2.6092E-02 | -2.4451E-02 | 1.0371E-02 | -2.9228E-02 |
| 2 | -1 | -7.7685E-02 | 9.7848E-02 | -2.4352E-01 | 2.5818E-01 | -6.9618E-02 | -1.8694E-01 | 1.2812E-01 |
| 4 | -1 | -9.4644E-02 | 2.3666E-01 | -1.5273E-01 | -2.1242E-02 | 1.7184E-01 | -1.6488E-01 | 6.8948E-02 |
| 5 | -5.0497 | -3.2767E-02 | 2.085E-01 | -9.168E-02 | -1.7698E-02 | 6.7782E-02 | 7.6518E-02 | -8.1474E-02 |
| 6 | -1 | -1.325E-01 | -1.1137E-02 | -8.129E-02 | 4.7686E-02 | -2.3688E-02 | 5.8306E-03 | 5.73E-02 |
| 7 | 4.3178 | -5.5495E-02 | 3.645E-02 | -1.505E-01 | 2.1189E-01 | -1.8264E-01 | 1.0221E-01 | -2.3803E-02 |
| 8 | -3.589 | -2.9925E-02 | 2.6697E-02 | 1.136E-02 | -2.3315E-03 | 3.4301E-04 | -7.259E-04 | -8.9418E-04 |
| 9 | -1.0059 | 8.6051E-02 | -1.161E-02 | 1.7268E-02 | -4.4581E-03 | -4.365E-04 | 7.9665E-05 | 0 |
| 10 | -10.269 | 4.7462E-02 | -1.4026E-01 | 1.0694E-01 | -5.2631E-02 | 1.45E-02 | -1.9555E-03 | 1.0293E-04 |
| 11 | 0.27438 | 2.9842E-02 | -1.1828E-01 | 7.77E-02 | -3.0156E-02 | 7.2452E-03 | -9.8547E-04 | 5.7138E-05 |
| 12 | 0.15879 | -9.9905E-03 | -6.0728E-02 | 5.4539E-02 | -1.8125E-02 | 3.0389E-03 | -2.5353E-04 | 8.1499E-06 |
| 13 | -1 | -6.5067E-02 | -1.3044E-02 | 2.269E-02 | -9.5138E-03 | 1.8982E-03 | -1.8077E-04 | 6.5793E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.48 | mm | 0.0438 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.22 | mm | 0.0418 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.94 | mm | 0.0395 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.34 | mm | 0.0267 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.65 | mm | 0.0292 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
