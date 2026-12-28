# Miniature camera lens, 5 elements, 9.62 mm, f/2.9

- lens: US10379322B2/embodiment-9
- source: US10379322B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.62
- f_number: 2.9
- half_field_deg: 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9.62 mm at f/2.9, with a half field of 16.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.778 | 0.924 | 1.511 / 56.8 | element 1, asphere |
| 2 | 9.985 | 0.146 | air | asphere |
| 3 | infinity | 0.181 | air | stop |
| 4 | -6.659 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.992 | 0.331 | air | asphere |
| 6 | 3.427 | 0.558 | 1.671 / 19.3 | element 3, asphere |
| 7 | 71.129 | 0.04 | air | asphere |
| 8 | 12.34 | 0.622 | 1.534 / 55.9 | element 4, asphere |
| 9 | -3.325 | 0.04 | air | asphere |
| 10 | 5.287 | 0.617 | 1.584 / 28.2 | element 5, asphere |
| 11 | 1.651 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.15 | air |  |
| 14 | infinity | 5.3 | 1.517 / 64.2 |  |
| 15 | infinity | 1.755 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.41992 | 1.7883E-03 | 3.2275E-03 | -3.3798E-03 | 1.129E-03 | -1.9031E-04 | 0 | 0 |
| 2 | -66.96 | 1.0375E-02 | -1.916E-03 | 1.8725E-03 | -1.5558E-03 | 2.2352E-04 | 0 | 0 |
| 4 | -97.941 | -1.14E-01 | 1.4065E-01 | -8.2207E-02 | 2.6645E-02 | -4.6426E-03 | 3.4401E-04 | 0 |
| 5 | -8.7356 | -1.2661E-01 | 1.2766E-01 | -5.4006E-02 | 6.0192E-03 | 2.9893E-03 | -1.0962E-03 | 1.1207E-04 |
| 6 | -3.0917 | -4.8295E-02 | -2.6813E-03 | 2.4675E-02 | -1.5641E-02 | 4.2779E-03 | -5.3367E-04 | 2.4595E-05 |
| 7 | -91.489 | 3.2171E-02 | -1.1842E-01 | 1.2579E-01 | -6.8557E-02 | 2.0586E-02 | -3.2883E-03 | 2.2128E-04 |
| 8 | 25.456 | 7.0691E-02 | -1.52E-01 | 1.407E-01 | -6.7388E-02 | 1.7244E-02 | -2.3265E-03 | 1.3609E-04 |
| 9 | -31.278 | 7.8012E-03 | -7.669E-02 | 1.0357E-01 | -6.3069E-02 | 1.984E-02 | -3.2056E-03 | 2.1505E-04 |
| 10 | -86.88 | 3.9136E-02 | -1.7225E-01 | 2.2453E-01 | -1.5597E-01 | 5.9252E-02 | -1.1654E-02 | 9.331E-04 |
| 11 | -9.2972 | 8.5367E-02 | -1.437E-01 | 1.5155E-01 | -1.0356E-01 | 4.2273E-02 | -9.2539E-03 | 8.3277E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.62 | mm | 0.0385 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.22 | mm | 0.0578 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.87 | mm | 0.031 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.35 | mm | 0.0428 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.97 | mm | 0.0398 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
