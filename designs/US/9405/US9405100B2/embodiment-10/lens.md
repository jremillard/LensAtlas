# Miniature camera lens, 6 elements, 3.59 mm, f/2.25

- lens: US9405100B2/embodiment-10
- source: US9405100B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.25
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.59 mm at f/2.25, with a
half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.217 | air | stop |
| 2 | 1.555 | 0.434 | 1.544 / 55.9 | element 1, asphere |
| 3 | 25.036 | 0.159 | air | asphere |
| 4 | -8.152 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | 7.921 | 0.252 | air | asphere |
| 6 | 6.513 | 0.408 | 1.544 / 55.9 | element 3, asphere |
| 7 | 8.787 | 0.259 | air | asphere |
| 8 | -3.391 | 0.51 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.125 | 0.159 | air | asphere |
| 10 | -2.52 | 0.601 | 1.544 / 55.9 | element 5, asphere |
| 11 | -6.969 | 0.15 | air | asphere |
| 12 | 2.819 | 0.552 | 1.614 / 25.6 | element 6, asphere |
| 13 | 1.156 | 0.45 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11562 | 6.1168E-03 | 4.8562E-02 | 5.7173E-02 | -4.8003E-01 | 9.3889E-01 | -6.4751E-01 | 0 |
| 3 | 44.393 | 3.6207E-03 | 8.4346E-02 | -3.2403E-01 | 6.8018E-01 | -8.8725E-01 | 2.6447E-01 | 0 |
| 4 | -0.99274 | -5.21E-03 | 2.8445E-01 | -1.017E+00 | 2.1072E+00 | -2.6876E+00 | 1.2659E+00 | 0 |
| 5 | -16.521 | -5.0513E-02 | 4.3775E-01 | -1.0549E+00 | 1.7532E+00 | -1.7284E+00 | 7.3759E-01 | 0 |
| 6 | -17.908 | -2.4346E-01 | 2.4538E-01 | -4.7435E-01 | 6.4246E-01 | -4.8003E-01 | 1.5835E-01 | 0 |
| 7 | 0.90788 | -1.4692E-01 | -2.8027E-02 | 3.451E-02 | -2.2892E-03 | 1.9669E-03 | 0 | 0 |
| 8 | -2.4468 | -4.3481E-02 | -1.0331E-01 | -8.7354E-03 | 2.5647E-01 | -1.8137E-01 | 3.5075E-02 | 0 |
| 9 | -1.0234 | 9.7231E-02 | -1.8397E-01 | 1.2484E-01 | 2.3661E-02 | -2.02E-02 | 9.3894E-05 | 0 |
| 10 | -32.379 | -2.1372E-02 | -1.7901E-04 | 3.6449E-03 | -2.7268E-03 | -5.4706E-04 | 0 | 0 |
| 11 | -82.036 | -1.2083E-02 | -3.0074E-03 | -1.3178E-03 | 5.0464E-04 | -9.1291E-05 | 0 | 0 |
| 12 | -37.322 | -1.5853E-01 | -1.1837E-02 | 9.9016E-02 | -7.7656E-02 | 2.7743E-02 | -4.7398E-03 | 3.146E-04 |
| 13 | -4.811 | -1.411E-01 | 7.7668E-02 | -2.9445E-02 | 7.2684E-03 | -1.2048E-03 | 1.2011E-04 | -5.1835E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.03 | mm | 0.0242 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.15 | mm | 0.0492 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 43.5 | mm | 0.348 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.87 | mm | 0.023 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.62 | mm | 0.061 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.65 | mm | 0.0292 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
