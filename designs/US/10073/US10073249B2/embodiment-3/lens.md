# Miniature camera lens, 6 elements, 3.53 mm, f/2.25

- lens: US10073249B2/embodiment-3
- source: US10073249B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.25
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.53 mm at f/2.25, with a half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.053 | air | stop |
| 2 | 3.129 | 0.238 | 1.64 / 23.3 | element 1, asphere |
| 3 | 2.264 | 0.125 | air | asphere |
| 4 | 1.805 | 0.705 | 1.544 / 55.9 | element 2, asphere |
| 5 | 6.787 | 0.146 | air | asphere |
| 6 | 2.081 | 0.29 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.179 | 0.451 | air | asphere |
| 8 | -27.987 | 0.568 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.066 | 0.259 | air | asphere |
| 10 | -1.492 | 0.316 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.159 | 0.04 | air | asphere |
| 12 | 2.782 | 0.748 | 1.64 / 23.3 | element 6, asphere |
| 13 | 1.072 | 0.65 | air | asphere |
| 14 | infinity | 0.195 | 1.517 / 64.2 |  |
| 15 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -15.48 | -5.03E-02 | -1.0664E-02 | 1.0128E-02 | -7.5543E-03 | 6.1979E-03 | 0 | 0 |
| 3 | -9.4969 | -1.0061E-01 | 3.5244E-03 | 9.7609E-03 | 6.284E-03 | -1.977E-03 | 0 | 0 |
| 4 | -2.899 | -1.7168E-02 | 1.9073E-02 | -1.7038E-02 | 1.4427E-02 | -5.3951E-03 | -3.28E-04 | 0 |
| 5 | 9.01 | -1.1655E-01 | 6.6317E-02 | -7.7285E-02 | 2.2709E-02 | 3.1787E-03 | -1.9156E-03 | 0 |
| 6 | -1.7427 | -1.9213E-01 | -7.464E-03 | -5.0345E-02 | 3.8501E-02 | -4.8364E-03 | 9.2297E-04 | 0 |
| 7 | -2.645 | -7.0445E-02 | -6.8169E-02 | 2.0998E-02 | 3.491E-02 | -2.8607E-02 | 6.6281E-03 | 0 |
| 8 | 20 | -4.7656E-03 | -2.4795E-02 | 2.5734E-02 | -2.3743E-02 | 1.478E-03 | 6.568E-03 | -1.7132E-03 |
| 9 | 3.1416 | -1.7986E-02 | -1.4637E-02 | 1.8902E-02 | -1.6441E-02 | 3.3798E-03 | 1.9112E-03 | 0 |
| 10 | -6.6777 | -1.0652E-02 | 6.9173E-03 | 3.4924E-02 | -4.9071E-02 | 2.556E-02 | -5.3466E-03 | 1.389E-04 |
| 11 | -3.5182 | -3.7861E-02 | 8.4338E-02 | -4.7919E-02 | 2.0812E-02 | -5.6914E-03 | 5.9821E-04 | -2.5852E-06 |
| 12 | -0.3837 | -2.5169E-01 | 1.3042E-01 | -7.0343E-02 | 2.745E-02 | -5.7757E-03 | 6.367E-04 | -3.7742E-05 |
| 13 | -4.7563 | -9.1828E-02 | 4.6708E-02 | -1.8997E-02 | 5.1207E-03 | -8.6149E-04 | 8.0608E-05 | -3.1647E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.35 | mm | 0.115 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.3 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 33.6 | mm | 0.269 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.28 | mm | 0.0502 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.93 | mm | 0.0474 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.29 | mm | 0.0263 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
