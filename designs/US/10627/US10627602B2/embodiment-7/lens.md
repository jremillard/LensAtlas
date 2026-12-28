# Miniature camera lens, 6 elements, 4.24 mm, f/2.2

- lens: US10627602B2/embodiment-7
- source: US10627602B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.2
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing apparatus and electronic device". It has 6 elements and 12 aspheric
surfaces. The focal length is 4.24 mm at f/2.2, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.313 | air | stop |
| 2 | 1.642 | 0.56 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.107 | 0.068 | air | asphere |
| 4 | 2.559 | 0.248 | 1.66 / 20.4 | element 2, asphere |
| 5 | 1.923 | 0.395 | air | asphere |
| 6 | 10.839 | 0.699 | 1.544 / 55.9 | element 3, asphere |
| 7 | -10.553 | 0.528 | air | asphere |
| 8 | -4.362 | 0.322 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.38 | 0.05 | air | asphere |
| 10 | 2.488 | 0.35 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.52 | 0.404 | air | asphere |
| 12 | 3.964 | 0.392 | 1.735 / 16.4 | element 6, asphere |
| 13 | 1.846 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.41776 | 1.2618E-02 | 1.0304E-02 | -7.9305E-03 | 1.1284E-02 | -6.4659E-03 | 1.9194E-03 | 0 |
| 3 | -67.99 | -7.7585E-02 | 1.5942E-01 | -1.1697E-01 | 1.6777E-02 | 2.9706E-02 | -1.4487E-02 | 0 |
| 4 | -6.8105 | -2.2151E-01 | 3.5754E-01 | -2.6537E-01 | 7.5224E-02 | 2.8089E-02 | -1.9802E-02 | 0 |
| 5 | -1.0373 | -1.0143E-01 | 1.542E-01 | -2.4209E-02 | -6.5314E-02 | 6.529E-02 | -1.237E-02 | 0 |
| 6 | 45.35 | -4.7039E-02 | -3.6627E-02 | 1.3453E-01 | -3.4055E-01 | 4.3859E-01 | -2.9766E-01 | 8.4669E-02 |
| 7 | 51.524 | -3.1176E-02 | -4.3231E-02 | 7.9576E-02 | -1.4792E-01 | 1.3954E-01 | -6.8973E-02 | 1.4277E-02 |
| 8 | -63.008 | -8.2637E-02 | 9.1966E-02 | -1.0074E-01 | 6.4058E-02 | -2.8343E-02 | 5.4179E-03 | -8.9431E-05 |
| 9 | -11.534 | -1.3804E-01 | 1.3609E-01 | -7.8838E-02 | 2.9297E-02 | -5.7972E-03 | 4.5233E-04 | 0 |
| 10 | -1.4554 | -1.2746E-01 | 1.7879E-02 | -3.421E-02 | 2.6613E-02 | -7.9183E-03 | 1.0621E-03 | -5.4496E-05 |
| 11 | -2.2223 | 1.2203E-02 | -9.5863E-02 | 6.1754E-02 | -2.1573E-02 | 4.1576E-03 | -4.0463E-04 | 1.5349E-05 |
| 12 | -11.426 | -2.6209E-01 | 1.7925E-01 | -7.2076E-02 | 1.7045E-02 | -2.3152E-03 | 1.679E-04 | -5.0463E-06 |
| 13 | -10.83 | -1.4318E-01 | 7.5055E-02 | -2.8229E-02 | 7.0062E-03 | -1.0588E-03 | 8.662E-05 | -2.9046E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.66 | mm | 0.0373 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.89 | mm | 0.111 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.95 | mm | 0.0796 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.83 | mm | 0.167 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 73.87 | mm | 0.591 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
