# Miniature camera lens, 8 elements, 4.06 mm, f/1.63

- lens: US10571661B2/embodiment-10
- source: US10571661B2
- example: Embodiment 10, TABLE-US-00045 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.06
- f_number: 1.63
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
assembly, imaging apparatus and electronic device". It has 8 elements and 16 aspheric surfaces. The
focal length is 4.06 mm at f/1.63, with a half field of 39.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.959 | 0.297 | 1.545 / 56 | element 1, asphere |
| 2 | 2.798 | 0.039 | air | asphere |
| 3 | 3.026 | 0.506 | 1.545 / 56 | element 2, asphere |
| 4 | 10.258 | -0.002 | air | asphere |
| 5 | infinity | 0.111 | air | stop |
| 6 | -1041.667 | 0.23 | 1.671 / 19.5 | element 3, asphere |
| 7 | 5.881 | 0.129 | air | asphere |
| 8 | 3.602 | 0.451 | 1.544 / 56 | element 4, asphere |
| 9 | -46.484 | 0.013 | air | asphere |
| 10 | infinity | 0.371 | air |  |
| 11 | -12.365 | 0.3 | 1.66 / 20.4 | element 5, asphere |
| 12 | 11.485 | 0.071 | air | asphere |
| 13 | -4.23 | 0.358 | 1.544 / 56 | element 6, asphere |
| 14 | -1.614 | 0.025 | air | asphere |
| 15 | 4.798 | 0.3 | 1.671 / 19.5 | element 7, asphere |
| 16 | 4.59 | 0.578 | air | asphere |
| 17 | 4.266 | 0.3 | 1.544 / 56 | element 8, asphere |
| 18 | 1.32 | 0.4 | air | asphere |
| 19 | infinity | 0.21 | 1.544 / 56 |  |
| 20 | infinity | 0.393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.60556 | -8.3741E-03 | -1.6417E-02 | 8.4071E-03 | -1.0182E-02 | 2.5311E-03 | 6.9747E-05 | 0 |
| 2 | -0.84455 | -2.6501E-02 | -4.6885E-02 | 1.1271E-01 | -7.5986E-02 | 1.5785E-02 | 0 | 0 |
| 3 | 2.1571 | -2.8003E-02 | -2.3213E-02 | 8.2872E-02 | -4.8074E-02 | 5.9742E-03 | 0 | 0 |
| 4 | 59.39 | -2.6517E-02 | -3.1824E-02 | -4.5687E-03 | 2.318E-02 | -9.8772E-03 | 0 | 0 |
| 6 | 90 | -2.4209E-02 | -4.5232E-02 | 8.198E-02 | -5.1736E-02 | 2.1854E-02 | -4.0277E-03 | 0 |
| 7 | -32.646 | -4.2746E-02 | 2.6258E-02 | -5.5389E-02 | 1.4472E-01 | -1.309E-01 | 4.6522E-02 | 0 |
| 8 | -16.787 | -2.0063E-02 | -4.6782E-02 | 3.2844E-02 | -3.8924E-02 | 2.5612E-02 | -3.0798E-03 | 0 |
| 9 | 90 | -1.7117E-02 | -9.7268E-02 | 1.293E-01 | -1.6023E-01 | 9.9797E-02 | -2.4716E-02 | 0 |
| 11 | 42.796 | -1.8856E-01 | 8.1209E-02 | -9.9971E-02 | -1.1909E-02 | 1.5529E-01 | -1.4019E-01 | 4.0116E-02 |
| 12 | -21.561 | -3.6612E-01 | 9.3632E-01 | -2.027E+00 | 2.2815E+00 | -1.3704E+00 | 4.133E-01 | -4.8441E-02 |
| 13 | 9.227 | -2.6363E-01 | 1.4858E+00 | -3.2684E+00 | 3.729E+00 | -2.3479E+00 | 7.7303E-01 | -1.0435E-01 |
| 14 | -1.1971 | 2.1795E-01 | -3.5621E-01 | 4.2151E-01 | -3.2367E-01 | 1.4055E-01 | -3.0273E-02 | 2.4202E-03 |
| 15 | -2.1723 | 2.3237E-01 | -6.188E-01 | 7.2908E-01 | -5.941E-01 | 3.2192E-01 | -1.133E-01 | 2.3351E-02 |
| 16 | -14.325 | 9.1735E-02 | -1.9923E-01 | 1.4721E-01 | -7.0472E-02 | 2.0536E-02 | -3.1933E-03 | 2.0136E-04 |
| 17 | -6.8662 | -4.586E-01 | 3.0887E-01 | -2.0552E-01 | 1.228E-01 | -4.9033E-02 | 1.2089E-02 | -1.7803E-03 |
| 18 | -7.1427 | -2.092E-01 | 1.1355E-01 | -3.8589E-02 | 2.5904E-03 | 4.0231E-03 | -1.9055E-03 | 4.027E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |
| 15 | -2.0978E-03 | 0 |
| 16 | 0 | 0 |
| 17 | 1.4424E-04 | -4.9635E-06 |
| 18 | -4.2922E-05 | 1.8691E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.06 | mm | 0.0162 | printed | TABLE-US-00045 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.67 | mm | 0.0854 | printed | TABLE-US-00045 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.69 | mm | 0.0615 | printed | TABLE-US-00045 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.72 | mm | 0.0698 | printed | TABLE-US-00045 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.16 | mm | 0.0493 | printed | TABLE-US-00045 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.98 | mm | 0.0718 | printed | TABLE-US-00045 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.58 | mm | 0.0366 | printed | TABLE-US-00045 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -373.64 | mm | 2.99 | printed | TABLE-US-00045 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -3.65 | mm | 0.0292 | printed | TABLE-US-00045 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
