# Miniature camera lens, 5 elements, 5.52 mm, f/2.84

- lens: US9606325B2/embodiment-6
- source: US9606325B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 2.84
- half_field_deg: 23.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.52 mm at f/2.84, with a half field of 23.1 degrees.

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
- Half field: 23.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.337 | air | stop |
| 2 | 1.547 | 0.843 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.334 | 0.066 | air | asphere |
| 4 | 5.814 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.632 | 0.465 | air | asphere |
| 6 | -3.215 | 0.317 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.239 | 0.952 | air | asphere |
| 8 | -7.796 | 0.7 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.626 | 0.456 | air | asphere |
| 10 | -19.117 | 0.312 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.376 | 0.55 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.28721 | 1.0184E-02 | 7.8349E-03 | -1.3968E-02 | 1.9277E-02 | -9.4085E-03 | 0 |
| 3 | 5.8497 | 8.7725E-02 | -1.6052E-01 | 2.2236E-01 | -1.6233E-01 | 3.6922E-02 | 0 |
| 4 | -68.732 | 3.0147E-02 | -1.5718E-01 | 3.1149E-01 | -2.4023E-01 | 3.8693E-02 | 0 |
| 5 | -2.7553 | 4.5891E-03 | 1.0328E-01 | -1.2642E-01 | 4.6217E-01 | -3.5228E-01 | 0 |
| 6 | 4.0611 | 9.1563E-02 | 2.8444E-03 | 3.2476E-02 | 2.2409E-01 | -1.8834E-01 | 0 |
| 7 | 11.725 | 9.8192E-02 | 2.0467E-02 | -5.5374E-03 | 1.3219E-01 | -8.3929E-02 | 0 |
| 8 | 27.791 | -6.1571E-03 | -3.5932E-02 | 1.1515E-02 | 5.3064E-04 | 7.6584E-04 | 0 |
| 9 | -7.253 | -7.3604E-04 | -5.1021E-02 | 3.0502E-02 | -9.6341E-03 | 1.4114E-03 | 0 |
| 10 | -72.365 | -1.2505E-01 | 2.724E-02 | 1.4096E-02 | -8.4589E-03 | 1.2075E-03 | 0 |
| 11 | -0.14295 | -1.7601E-01 | 7.815E-02 | -2.4585E-02 | 5.2912E-03 | -8.1172E-04 | 6.2335E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.43 | mm | 0.0194 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.63 | mm | 0.029 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -27.47 | mm | 0.22 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.96 | mm | 0.0797 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.25 | mm | 0.042 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
