# Miniature camera lens, 6 elements, 4.25 mm, f/2.24

- lens: US9195030B2/embodiment-4
- source: US9195030B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 2.24
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
4.25 mm at f/2.24, with a half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.313 | air | stop |
| 2 | 1.553 | 0.369 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.867 | 0.214 | air | asphere |
| 4 | 1.848 | 0.356 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.711 | 0.142 | air | asphere |
| 6 | 48.685 | 0.333 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.878 | 0.12 | air | asphere |
| 8 | -1.416 | 0.854 | 1.64 / 23.3 | element 4, asphere |
| 9 | -4.154 | 0.118 | air | asphere |
| 10 | 2.014 | 0.5 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.365 | 0.819 | air | asphere |
| 12 | 14.248 | 0.415 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.987 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.298 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.61852 | -3.0507E-02 | -5.6718E-02 | 2.766E-01 | -5.9173E-01 | 5.9845E-01 | -2.4773E-01 | 0 |
| 3 | 1.1613 | -1.3002E-01 | 2.8639E-02 | 3.7701E-02 | -2.0435E-01 | 2.3804E-01 | -1.5941E-01 | 0 |
| 4 | -6.6738 | -4.1031E-02 | -8.1545E-02 | -1.7345E-01 | 3.5222E-01 | -4.604E-01 | 2.0772E-01 | 0 |
| 5 | -22.004 | -7.6725E-02 | -3.1549E-01 | 3.4136E-01 | -5.3762E-01 | 6.2658E-01 | -2.1043E-01 | 0 |
| 6 | -2.1551 | -9.9449E-02 | -1.2999E-01 | -2.5851E-01 | 4.6967E-01 | -4.8799E-02 | -8.8108E-02 | 0 |
| 7 | -8.9132 | -5.353E-02 | -1.1843E-01 | -1.1594E-02 | 3.3149E-01 | -3.5174E-01 | 1.2808E-01 | 0 |
| 8 | -0.91185 | 1.017E-01 | -1.8128E-01 | 3.7103E-01 | -3.6408E-01 | 2.0846E-01 | -5.2941E-02 | 0 |
| 9 | -0.70392 | -1.0207E-01 | 1.8863E-01 | -1.5581E-01 | 1.0079E-01 | -3.6192E-02 | 4.9862E-03 | 0 |
| 10 | -14.292 | 1.935E-02 | -3.3744E-02 | 1.936E-02 | -5.5211E-03 | 4.6265E-04 | 8.292E-05 | -1.4345E-05 |
| 11 | -4.7274 | 3.3697E-02 | -4.4985E-02 | 2.4675E-02 | -7.5916E-03 | 1.2811E-03 | -1.0694E-04 | 3.1672E-06 |
| 12 | 25.706 | -1.9429E-01 | 1.2202E-01 | -5.4497E-02 | 1.58E-02 | -2.6461E-03 | 2.3271E-04 | -8.3812E-06 |
| 13 | -9.6203 | -1.0101E-01 | 5.4207E-02 | -2.0944E-02 | 5.1372E-03 | -7.8056E-04 | 6.6228E-05 | -2.3514E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.03 | mm | 0.0962 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.34 | mm | 0.0507 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.82 | mm | 0.0306 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.29 | mm | 0.0343 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
