# Miniature camera lens, 6 elements, 6.83 mm, f/2.82

- lens: US9488808B1/embodiment-8
- source: US9488808B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.83
- f_number: 2.82
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.83 mm at f/2.82, with a half field of 23 degrees.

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
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.677 | 0.887 | 1.544 / 55.9 | element 1, asphere |
| 2 | -17.543 | -0.087 | air | asphere |
| 3 | infinity | 0.137 | air | stop |
| 4 | -47.245 | 0.3 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.114 | 0.335 | air | asphere |
| 6 | 7.035 | 0.402 | 1.639 / 23.5 | element 3, asphere |
| 7 | 10.501 | 0.169 | air | asphere |
| 8 | -45.017 | 0.34 | 1.544 / 55.9 | element 4, asphere |
| 9 | 4.558 | 0.371 | air | asphere |
| 10 | 7.345 | 0.4 | 1.639 / 23.5 | element 5, asphere |
| 11 | 21.428 | 1.521 | air | asphere |
| 12 | -2.704 | 0.499 | 1.544 / 55.9 | element 6, asphere |
| 13 | -6.797 | -0.2 | air | asphere |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.413 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.6248 | 1.445E-01 | -9.0903E-02 | 6.3899E-02 | -3.3089E-02 | 5.2355E-03 | -1.0086E-03 | 0 |
| 2 | 10.013 | -1.1902E-01 | 3.4401E-01 | -5.1746E-01 | 4.0165E-01 | -1.6314E-01 | 2.6794E-02 | 0 |
| 4 | 69.603 | -1.5478E-01 | 5.3452E-01 | -7.5153E-01 | 6.175E-01 | -2.656E-01 | 4.7083E-02 | 0 |
| 5 | 7.1917 | -1.3207E-01 | 3.657E-01 | -3.7892E-01 | 2.3795E-01 | 1.0689E-01 | -1.3551E-01 | 0 |
| 6 | -24.36 | -1.3235E-01 | 1.9876E-01 | -2.0307E-02 | 1.4762E-02 | 7.6958E-04 | -2.153E-02 | 0 |
| 7 | 89.69 | -1.8991E-01 | 3.2715E-01 | -1.5146E-01 | -6.1641E-02 | 2.3724E-01 | -1.3563E-01 | 0 |
| 8 | 15.391 | -1.9072E-01 | 4.815E-01 | -5.5515E-01 | 2.8092E-01 | 3.7067E-02 | -4.9472E-02 | 0 |
| 9 | -8.3513 | -1.1131E-01 | 4.1094E-01 | -5.5591E-01 | 4.0306E-01 | -1.5261E-01 | 2.54E-02 | 0 |
| 10 | 14.261 | -1.3824E-01 | 1.6932E-01 | -9.5185E-02 | 2.6501E-02 | -2.7971E-03 | -2.9446E-04 | 0 |
| 11 | 90 | -8.6454E-02 | 9.1772E-02 | -5.6137E-02 | 3.3502E-02 | -1.5087E-02 | 3.5445E-03 | -3.349E-04 |
| 12 | 0.16777 | -1.0442E-01 | 1.0696E-01 | -6.1209E-02 | 1.9175E-02 | -2.9573E-03 | 1.9328E-04 | -2.3601E-06 |
| 13 | -19.065 | -1.2712E-01 | 9.0677E-02 | -4.0454E-02 | 9.7446E-03 | -1.196E-03 | 4.7399E-05 | 2.2272E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.83 | mm | 0.0273 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.56 | mm | 0.0365 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 31.92 | mm | 0.255 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.59 | mm | 0.0607 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.3 | mm | 0.138 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.63 | mm | 0.069 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
