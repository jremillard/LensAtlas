# Wide-angle lens, 6 elements, 2.08 mm, f/2.45

- lens: US9952412B2/embodiment-1
- source: US9952412B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.08
- f_number: 2.45
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.08 mm at f/2.45, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.66 | 0.459 | 1.545 / 56 | element 1, asphere |
| 2 | 2.959 | 0.481 | air | asphere |
| 3 | -100 | 0.444 | 1.671 / 19.5 | element 2, asphere |
| 4 | 28.553 | 0.055 | air | asphere |
| 5 | infinity | 0.028 | air | stop |
| 6 | 24.094 | 0.622 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.594 | 0.06 | air | asphere |
| 8 | 1.896 | 0.55 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.377 | 0.067 | air | asphere |
| 10 | -15.054 | 0.333 | 1.639 / 23.5 | element 5, asphere |
| 11 | 1.871 | 1.014 | air | asphere |
| 12 | 2.613 | 0.478 | 1.671 / 19.5 | element 6, asphere |
| 13 | 1.849 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.191 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.2426 | 3.1862E-01 | -3.1636E-01 | 2.5649E-01 | -1.4036E-01 | 4.2315E-02 | -5.1667E-03 | 0 |
| 2 | -89.519 | 9.5726E-01 | -1.4928E+00 | 2.6402E+00 | -2.0236E+00 | -1.2491E-01 | 6.4061E-01 | 0 |
| 3 | -36.365 | -2.9768E-02 | -4.4915E-01 | 8.0357E-01 | -1.8219E+00 | 1.5702E+00 | 0 | 0 |
| 4 | -66.302 | 1.1393E-01 | -4.5821E-01 | 1.2364E+00 | -3.7863E+00 | 6.4294E+00 | 0 | 0 |
| 6 | 90 | 1.543E-01 | -6.286E-01 | 1.3694E+00 | -3.2234E+00 | 1.973E+00 | 3.1694E+00 | 0 |
| 7 | 1.9244 | -8.5996E-01 | 4.2777E+00 | -1.4194E+01 | 2.8213E+01 | -3.0697E+01 | 1.3766E+01 | 0 |
| 8 | -56.603 | -9.0163E-02 | 6.586E-01 | -2.4546E+00 | 4.9E+00 | -5.4773E+00 | 3.2881E+00 | -8.1506E-01 |
| 9 | -10.883 | 1.3025E-01 | -4.8367E-01 | -3.2229E-01 | 2.5431E+00 | -3.6407E+00 | 2.3358E+00 | -5.7874E-01 |
| 10 | 25.373 | 3.0516E-01 | -6.9029E-01 | -2.5031E-01 | 2.3564E+00 | -3.2312E+00 | 1.9467E+00 | -4.5532E-01 |
| 11 | -23.742 | 4.6016E-01 | -9.0471E-01 | 1.0889E+00 | -8.399E-01 | 3.9902E-01 | -1.0576E-01 | 1.1871E-02 |
| 12 | -11.654 | -1.335E-01 | -4.6654E-02 | 9.7151E-02 | -7.619E-02 | 3.2345E-02 | -6.7032E-03 | 5.3332E-04 |
| 13 | -1.3661 | -1.8116E-01 | 3.7284E-02 | 1.9318E-02 | -2.1789E-02 | 8.3134E-03 | -1.5235E-03 | 1.1242E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.08 | mm | 0.00832 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -33.07 | mm | 0.265 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.77 | mm | 0.0222 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.03 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.59 | mm | 0.0207 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.61 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
