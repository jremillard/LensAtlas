# Miniature camera lens, 6 elements, 4.23 mm, f/2.05

- lens: US9268116B2/embodiment-5
- source: US9268116B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.23
- f_number: 2.05
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.23 mm at f/2.05, with a
half field of 37.5 degrees.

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
| 1 | infinity | -0.255 | air | stop |
| 2 | 1.863 | 0.637 | 1.565 / 58 | element 1, asphere |
| 3 | 16.48 | 0.136 | air | asphere |
| 4 | -3.699 | 0.265 | 1.64 / 23.3 | element 2, asphere |
| 5 | -9.108 | 0.269 | air | asphere |
| 6 | 3.562 | 0.31 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.924 | 0.24 | air | asphere |
| 8 | 30.082 | 0.547 | 1.544 / 55.9 | element 4, asphere |
| 9 | 44.099 | 0.211 | air | asphere |
| 10 | 538.276 | 0.793 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.255 | 0.242 | air | asphere |
| 12 | -6.663 | 0.521 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.303 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.339 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -10.179 | 1.8997E-01 | -2.0479E-01 | 2.2008E-01 | -1.7906E-01 | 8.1513E-02 | -2.0169E-02 |
| 3 | -1 | -4.0974E-02 | -4.4069E-02 | 1.2524E-01 | -2.0961E-01 | 1.5799E-01 | -4.4418E-02 |
| 4 | 0.1549 | 2.9946E-02 | 1.2517E-02 | 6.8847E-02 | -1.6697E-01 | 1.5135E-01 | -4.4023E-02 |
| 5 | -30 | 1.6699E-02 | 6.6057E-02 | -3.0921E-02 | -4.7229E-02 | 6.331E-02 | -2.4196E-02 |
| 6 | 2.9311 | -1.6008E-01 | 3.2536E-02 | -8.0284E-02 | 6.8813E-02 | -6.8723E-02 | 2.591E-02 |
| 7 | 2.9615 | -1.283E-01 | 8.5333E-03 | -7.1691E-03 | -3.7846E-03 | 1.1377E-03 | 1.8563E-03 |
| 8 | 0 | -5.7826E-02 | -1.9372E-02 | 2.9702E-02 | -7.241E-03 | 3.1294E-03 | -9.7049E-04 |
| 9 | -1 | -5.5815E-02 | -4.2413E-02 | -8.1273E-03 | 1.8987E-02 | -2.195E-03 | -4.303E-04 |
| 10 | -1 | 2.4631E-02 | 1.1906E-02 | -6.2686E-02 | 4.3251E-02 | -1.2796E-02 | 1.3718E-03 |
| 11 | -5.4952 | -3.9834E-02 | 8.918E-02 | -4.4441E-02 | 1.0904E-02 | -1.3997E-03 | 7.1585E-05 |
| 12 | 0.01988 | -6.397E-02 | 1.443E-03 | 1.1069E-02 | -2.8298E-03 | 2.0593E-04 | 1.7012E-07 |
| 13 | -7.3852 | -5.4708E-02 | 1.6697E-02 | -3.7696E-03 | 5.311E-04 | -4.511E-05 | 1.7948E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.23 | mm | 0.0169 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.92 | mm | 0.0794 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -31.48 | mm | 0.252 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 171.56 | mm | 1.37 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.34 | mm | 0.0187 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.99 | mm | 0.0159 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
