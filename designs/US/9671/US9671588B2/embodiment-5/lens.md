# Miniature camera lens, 6 elements, 4.13 mm, f/2.2

- lens: US9671588B2/embodiment-5
- source: US9671588B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.13
- f_number: 2.2
- half_field_deg: 36.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.13 mm at f/2.2, with a half field of 36.4 degrees.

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
- Half field: 36.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.255 | air | stop |
| 2 | 1.5 | 0.3 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.371 | 0.151 | air | asphere |
| 4 | 1.865 | 0.612 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.576 | 0.05 | air | asphere |
| 6 | -8.368 | 0.265 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.231 | 0.426 | air | asphere |
| 8 | 2.892 | 0.319 | 1.639 / 23.5 | element 4, asphere |
| 9 | 3.308 | 0.45 | air | asphere |
| 10 | -1.768 | 0.565 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.784 | 0.05 | air | asphere |
| 12 | 5.648 | 0.445 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.942 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.457 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.55896 | -4.7192E-02 | 1.3599E-02 | -1.8138E-02 | -1.7872E-02 | 0 | 0 |
| 3 | -1.4494 | -7.0688E-02 | 6.7547E-02 | -9.4969E-02 | 0 | 0 | 0 |
| 4 | -6.3163 | 3.9453E-02 | -4.779E-02 | -1.5747E-02 | 2.6867E-03 | 0 | 0 |
| 5 | -56.354 | -2.057E-02 | -1.9058E-01 | 2.3811E-01 | -9.1459E-02 | 0 | 0 |
| 6 | -43.569 | 1.8352E-01 | -4.1269E-01 | 5.0227E-01 | -2.4357E-01 | 2.7318E-02 | 0 |
| 7 | 5.3797 | 3.33E-02 | -7.7319E-02 | 8.0864E-02 | -3.4197E-02 | 3.8233E-04 | 0 |
| 8 | -9.0249 | -9.809E-02 | 3.2554E-02 | -3.1922E-02 | -3.2857E-02 | 1.7673E-02 | 0 |
| 9 | -18.336 | -1.0549E-01 | 5.8699E-02 | -5.4107E-02 | 4.0901E-03 | 7.7777E-03 | -1.352E-03 |
| 10 | -3.9819 | -2.6887E-01 | 1.3592E-01 | 1.9802E-01 | -2.267E-01 | 8.5227E-02 | -1.1376E-02 |
| 11 | -3.0957 | -1.1386E-01 | -9.7432E-02 | 3.0547E-01 | -2.0319E-01 | 5.6128E-02 | -5.7523E-03 |
| 12 | 1.9367 | -5.3755E-02 | 2.7217E-02 | -1.1348E-02 | 2.15E-03 | -1.5555E-04 | 2.0108E-06 |
| 13 | -6.9866 | -6.2835E-02 | 2.6537E-02 | -8.0041E-03 | 1.3291E-03 | -1.2193E-04 | 5.0552E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.13 | mm | 0.0165 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -166.89 | mm | 1.34 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.62 | mm | 0.029 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 27.68 | mm | 0.221 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.15 | mm | 0.0172 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.15 | mm | 0.0172 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated -162.242): nearly powerless element (-166.89 printed,
  -162 from the rounded table).
