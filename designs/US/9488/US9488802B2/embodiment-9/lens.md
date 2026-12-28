# Miniature camera lens, 6 elements, 3.24 mm, f/2.45

- lens: US9488802B2/embodiment-9
- source: US9488802B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.24
- f_number: 2.45
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.24 mm at f/2.45, with a half field
of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.086 | air | stop |
| 2 | 2.33 | 0.334 | 1.566 / 61.1 | element 1, asphere |
| 3 | 7.85 | 0.076 | air | asphere |
| 4 | 3.044 | 0.282 | 1.633 / 23.4 | element 2, asphere |
| 5 | 3.315 | 0.257 | air | asphere |
| 6 | -28.541 | 0.629 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.927 | 0.185 | air | asphere |
| 8 | -0.9 | 0.336 | 1.633 / 23.4 | element 4, asphere |
| 9 | -1.853 | 0.05 | air | asphere |
| 10 | -59.373 | 0.916 | 1.535 / 56.3 | element 5, asphere |
| 11 | -0.851 | 0.056 | air | asphere |
| 12 | 3.813 | 0.464 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.699 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.6579 | 3.7611E-04 | 3.5085E-01 | -1.1174E+00 | 1.1395E+00 | 2.0282E+00 | -3.6199E+00 |
| 3 | 0.23322 | -1.8425E-01 | 3.0351E-01 | 2.8999E-01 | -1.1537E+00 | 6.6955E-01 | -3.4243E-01 |
| 4 | -19.999 | -3.1653E-01 | 5.7514E-01 | -1.0964E+00 | 1.125E+00 | 1.4439E-02 | -1.9141E+00 |
| 5 | -3.1164 | -2.8028E-01 | 1.4049E-01 | -1.6707E-01 | 1.1201E-01 | -2.7001E-01 | 1.111E-01 |
| 6 | -1 | -1.1874E-01 | -8.73E-02 | 1.2137E-01 | -1.3086E-01 | -1.1287E-01 | 1.2615E-01 |
| 7 | 0.28014 | -2.5061E-02 | -1.9139E-01 | 4.9338E-02 | 1.2014E-02 | -8.9646E-03 | 3.4752E-04 |
| 8 | -1.1162 | 2.9924E-01 | -9.0597E-01 | 1.1222E+00 | -9.2228E-01 | 6.007E-01 | -1.8996E-01 |
| 9 | -1.187 | 1.2198E-01 | -2.7603E-01 | 3.2651E-01 | -2.4657E-01 | 1.2932E-01 | -2.823E-02 |
| 10 | -17.665 | -1.7204E-01 | 1.4571E-01 | -1.0227E-01 | 1.4052E-02 | 3.7322E-03 | 2.0052E-03 |
| 11 | -4.0404 | -7.3104E-02 | -3.6228E-02 | 1.0548E-01 | -8.2912E-02 | 2.6541E-02 | -2.8219E-03 |
| 12 | -1 | -1.4166E-01 | 3.943E-02 | -7.6939E-03 | 5.9497E-04 | 1.7207E-04 | -2.7531E-05 |
| 13 | -4.2474 | -6.9781E-02 | 2.2733E-02 | -6.0519E-03 | 1.0304E-03 | -1.0923E-04 | 5.5361E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.24 | mm | 0.013 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.73 | mm | 0.0458 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 41.93 | mm | 0.335 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.83 | mm | 0.0306 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.2 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.61 | mm | 0.0129 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.69 | mm | 0.0135 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
