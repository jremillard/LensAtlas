# Miniature camera lens, 5 elements, 3.83 mm, f/2.6

- lens: US8717688B2/embodiment-7
- source: US8717688B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.6
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.83 mm at f/2.6, with a half field
of 36.3 degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.168 | air | stop |
| 2 | 1.43 | 0.46 | 1.544 / 55.9 | element 1, asphere |
| 3 | 9.017 | 0.197 | air | asphere |
| 4 | -6.158 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 12.242 | 0.203 | air | asphere |
| 6 | 4.553 | 0.309 | 1.544 / 55.9 | element 3, asphere |
| 7 | -12.865 | 0.417 | air | asphere |
| 8 | -0.858 | 0.28 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.055 | 0.185 | air | asphere |
| 10 | 3.183 | 1.147 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.908 | 0.6 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.28936 | -9.4428E-03 | -2.4978E-02 | -7.7153E-02 | 1.2004E-02 | -1.6877E-01 | 5.3287E-03 | 0 |
| 3 | 16.878 | -1.0702E-01 | -9.1052E-02 | 6.0329E-03 | -7.4998E-02 | 4.0261E-02 | -8.4396E-03 | 0 |
| 4 | -90 | -1.7763E-01 | 3.892E-01 | -3.0031E-01 | 2.8018E-01 | -1.2877E-03 | -6.1579E-02 | 0 |
| 5 | 20 | -1.7983E-01 | 4.7494E-01 | -2.3493E-01 | 1.7529E-01 | -1.7437E-03 | 4.73E-03 | 0 |
| 6 | -90 | -1.8546E-01 | -1.867E-01 | 2.2325E-01 | 9.4372E-02 | -2.2848E-01 | 3.0548E-01 | -1.549E-01 |
| 7 | 20 | -8.9055E-02 | -1.9336E-01 | 1.6067E-01 | 5.1401E-02 | -2.0814E-02 | -5.4484E-03 | 0 |
| 8 | -2.4571 | 1.1286E-01 | -4.1278E-01 | 4.4351E-01 | -1.5593E-01 | -2.1719E-02 | 6.8481E-04 | -3.3503E-03 |
| 9 | -0.60775 | 1.739E-01 | -1.1395E-01 | 5.1313E-02 | 5.4032E-02 | -2.496E-02 | -2.6943E-02 | 1.5227E-02 |
| 10 | -43.806 | -1.4602E-01 | 4.5465E-02 | -1.5645E-02 | 2.7496E-03 | 8.6615E-04 | -5.5623E-05 | -5.2443E-05 |
| 11 | -10.108 | -5.821E-02 | 1.9339E-02 | -6.5404E-03 | 1.3437E-03 | -1.5334E-04 | 7.1688E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.27 | mm | 0.0502 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.22 | mm | 0.0498 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.09 | mm | 0.129 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.81 | mm | 0.102 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
