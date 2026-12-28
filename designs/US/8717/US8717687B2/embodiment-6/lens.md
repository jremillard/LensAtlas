# Miniature camera lens, 5 elements, 2.92 mm, f/1.79

- lens: US8717687B2/embodiment-6
- source: US8717687B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.92
- f_number: 1.79
- half_field_deg: 33.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.92 mm at f/1.79, with a half field of
33.8 degrees.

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
- Half field: 33.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.71863 | 0.542 | 1.544 / 55.9 | element 1, asphere |
| 3 | 226.5263 | 0.191 | air | asphere |
| 4 | 36.4093 | 0.251 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.37776 | 0.156 | air | asphere |
| 6 | 2.81124 | 0.528 | 1.544 / 55.9 | element 3, asphere |
| 7 | 77.6762 | 0.288 | air | asphere |
| 8 | -3.7259 | 0.538 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.71352 | 0.05 | air | asphere |
| 10 | -5.0392 | 0.611 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.86726 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.241 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.541364 | -3.7086E-02 | 1.06995E-01 | -4.67024E-01 | 6.6984E-01 | -4.01306E-01 | -1.04086E-01 | 8.36021E-04 |
| 3 | -1 | -5.24711E-02 | -1.55566E-01 | 2.315E-01 | -5.5421E-01 | 6.99044E-01 | -8.29564E-01 | 4.67095E-01 |
| 4 | 10 | -2.4476E-01 | 1.49342E-01 | -4.39776E-01 | 9.17764E-01 | -1.43368E+00 | 9.0547E-01 | 4.48389E-03 |
| 5 | -9.34528 | -1.68333E-01 | 2.35061E-01 | -3.12379E-01 | 2.12406E-01 | -5.37285E-02 | -5.69246E-02 | 4.09839E-02 |
| 6 | -51.6238 | 1.16134E-01 | -2.65785E-01 | 2.01303E-01 | -2.59356E-02 | -7.84629E-02 | -7.28589E-03 | 2.0553E-02 |
| 7 | -20 | -1.89176E-01 | 4.68561E-01 | -7.97355E-01 | 5.1055E-01 | -1.27709E-02 | -1.98981E-01 | 8.50954E-02 |
| 8 | 2.88857 | -3.16277E-01 | 6.13392E-01 | -5.33687E-01 | 1.85654E-01 | -4.92174E-02 | -1.5027E-02 | 1.05868E-02 |
| 9 | -3.29708 | -2.34274E-01 | 2.44879E-01 | -2.95627E-02 | -4.00122E-02 | 7.28387E-03 | 1.40404E-03 | 1.20768E-03 |
| 10 | -1 | 1.927E-02 | -8.26176E-02 | 4.67778E-02 | -1.49216E-02 | 3.15151E-03 | -8.19066E-04 | 2.73739E-04 |
| 11 | -6.13143 | -8.48772E-02 | 3.73628E-02 | -1.32394E-02 | 2.4399E-03 | -2.68962E-04 | 1.55768E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.92 | mm | 0.0117 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.99 | mm | 0.0319 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.35 | mm | 0.0428 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.53 | mm | 0.0122 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.31 | mm | 0.0105 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
