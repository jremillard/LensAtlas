# Miniature camera lens, 5 elements, 7.57 mm, f/2.82

- lens: US11442256B2/embodiment-2
- source: US11442256B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.57
- f_number: 2.82
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 7.57 mm at f/2.82, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.455 | air | stop |
| 2 | 1.866 | 0.943 | 1.544 / 56 | element 1, asphere |
| 3 | -100.288 | 0.035 | air | asphere |
| 4 | 14.16 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.788 | 0.361 | air | asphere |
| 6 | infinity | 1.35 | air |  |
| 7 | -5.754 | 0.279 | 1.582 / 30.2 | element 3, asphere |
| 8 | 11.129 | 1.224 | air | asphere |
| 9 | -8.332 | 0.58 | 1.669 / 19.5 | element 4, asphere |
| 10 | -2.604 | 0.071 | air | asphere |
| 11 | -1.807 | 0.3 | 1.544 / 56 | element 5, asphere |
| 12 | -6.647 | 0.3 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.624 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30468 | 2.8138E-03 | 8.5384E-03 | -1.9878E-02 | 2.2751E-02 | -1.2113E-02 | 2.24E-03 | 0 |
| 3 | -90 | -1.4507E-01 | 3.175E-01 | -2.9237E-01 | 1.2716E-01 | -2.5111E-02 | 2.923E-03 | -4.5241E-04 |
| 4 | -3.0102 | -1.6009E-01 | 3.5795E-01 | -2.9118E-01 | 7.9676E-02 | 1.6785E-02 | -8.132E-03 | 0 |
| 5 | -33.841 | 5.326E-02 | 1.7354E-02 | 5.2703E-02 | -1.1972E-01 | 8.9563E-02 | -1.999E-02 | 0 |
| 7 | -0.25839 | 7.9679E-04 | 1.5608E-02 | -1.5698E-02 | 1.8068E-02 | -5.8886E-02 | 3.2249E-02 | 0 |
| 8 | -11.955 | 4.356E-02 | 2.4749E-02 | 2.104E-02 | -3.1867E-02 | -1.0083E-02 | 1.1897E-02 | 0 |
| 9 | 2.1872 | -1.0235E-02 | -1.1549E-01 | 1.6718E-01 | -1.8632E-01 | 1.6585E-01 | -8.9687E-02 | 2.7089E-02 |
| 10 | 0.070211 | 2.7622E-01 | -1.1116E+00 | 1.9032E+00 | -1.8086E+00 | 9.9371E-01 | -3.0953E-01 | 5.0011E-02 |
| 11 | -1.2536 | 3.0393E-01 | -1.2822E+00 | 2.6916E+00 | -2.9838E+00 | 1.9252E+00 | -7.5318E-01 | 1.7592E-01 |
| 12 | -5.6637 | -1.1925E-01 | 1.6374E-01 | 1.5688E-02 | -1.4702E-01 | 1.1579E-01 | -4.5535E-02 | 1.018E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -4.2216E-03 | 2.5668E-04 |
| 10 | -3.0787E-03 | -3.4658E-05 |
| 11 | -2.2448E-02 | 1.1939E-03 |
| 12 | -1.2467E-03 | 6.6042E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.57 | mm | 0.0303 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.17 | mm | 0.0654 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.47 | mm | 0.0518 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.44 | mm | 0.0435 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.66 | mm | 0.0373 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
