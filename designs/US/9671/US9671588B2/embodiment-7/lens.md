# Miniature camera lens, 6 elements, 3.68 mm, f/2.08

- lens: US9671588B2/embodiment-7
- source: US9671588B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 2.08
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.68 mm at f/2.08, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.173 | air | stop |
| 2 | 1.899 | 0.3 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.846 | 0.116 | air | asphere |
| 4 | 2.3 | 0.554 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.035 | 0.081 | air | asphere |
| 6 | -38.337 | 0.24 | 1.633 / 23.4 | element 3, asphere |
| 7 | 2.79 | 0.286 | air | asphere |
| 8 | 3.425 | 0.258 | 1.633 / 23.4 | element 4, asphere |
| 9 | 3.34 | 0.364 | air | asphere |
| 10 | -9.692 | 0.867 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.942 | 0.05 | air | asphere |
| 12 | 2.933 | 0.458 | 1.53 / 55.8 | element 6, asphere |
| 13 | 0.72 | 0.75 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.95669 | -3.9422E-02 | 3.6432E-03 | -5.6239E-03 | -1.5854E-02 | 1.51E-04 | -2.9618E-12 | -3.0325E-13 |
| 3 | -2.2189 | -9.3177E-02 | 2.3632E-02 | -6.4246E-02 | 1.5019E-02 | -7.1739E-04 | 4.2165E-12 | 5.8639E-13 |
| 4 | -9.9136 | 1.0236E-02 | -6.0008E-02 | -3.4128E-02 | 1.8394E-02 | -3.5962E-04 | -8.4906E-04 | -1.3039E-12 |
| 5 | -59.386 | -1.3459E-02 | -1.9883E-01 | 1.7984E-01 | -5.9817E-02 | 3.851E-04 | 3.1939E-04 | 2.4245E-12 |
| 6 | 90 | 1.2391E-01 | -4.3066E-01 | 4.4249E-01 | -2.0518E-01 | 4.0032E-02 | 5.3024E-05 | 1.5149E-04 |
| 7 | 3.4245 | -8.7816E-03 | -1.2269E-01 | 1.0769E-01 | -5.6384E-02 | 1.0816E-02 | 5.684E-06 | -2.1479E-05 |
| 8 | -47.361 | -5.3418E-02 | -2.5685E-02 | 6.2631E-03 | 1.1778E-02 | -5.2422E-03 | -2.5121E-06 | -6.5874E-06 |
| 9 | -20.709 | -9.5577E-02 | 2.3691E-02 | -1.9846E-02 | -1.2449E-02 | 2.2092E-02 | -5.6189E-03 | -9.2016E-06 |
| 10 | -4.6097 | 7.8529E-02 | -1.2547E-01 | 1.3612E-01 | -9.6794E-02 | 3.6505E-02 | -5.4061E-03 | -1.4484E-04 |
| 11 | -5.6391 | -1.0613E-01 | 1.285E-01 | -1.2213E-01 | 9.4158E-02 | -4.0036E-02 | 8.2931E-03 | -6.6813E-04 |
| 12 | 0.14561 | -2.1438E-01 | 7.8166E-02 | -2.2919E-02 | 8.2159E-03 | -2.2675E-03 | 3.2862E-04 | -1.873E-05 |
| 13 | -4.5463 | -8.937E-02 | 3.4161E-02 | -1.0138E-02 | 1.9611E-03 | -2.3819E-04 | 1.6232E-05 | -4.4817E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 122.76 | mm | 0.982 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1256.25 | mm | 10.1 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.85 | mm | 0.0148 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.94 | mm | 0.0155 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 1204.1): nearly powerless element (1256.25 printed,
  1204 from the rounded table).
