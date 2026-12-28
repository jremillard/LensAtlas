# Miniature camera lens, 5 elements, 3.81 mm, f/2.07

- lens: US9201215B2/embodiment-7
- source: US9201215B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.81
- f_number: 2.07
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.81 mm at f/2.07, with a
half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.318 | air | stop |
| 2 | 1.348 | 0.591 | 1.544 / 55.9 | element 1, asphere |
| 3 | 16.992 | 0.01 | air | asphere |
| 4 | infinity | 0.025 | air |  |
| 5 | -58.506 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 6 | 4.368 | 0.419 | air | asphere |
| 7 | -7.691 | 0.337 | 1.64 / 23.3 | element 3, asphere |
| 8 | -7.372 | 0.491 | air | asphere |
| 9 | -6.677 | 0.317 | 1.64 / 23.3 | element 4, asphere |
| 10 | -17.432 | 0.1 | air | asphere |
| 11 | 1.725 | 0.808 | 1.544 / 55.9 | element 5, asphere |
| 12 | 1.407 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.344 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1458 | -2.6699E-02 | 1.2577E-01 | -4.0995E-01 | 5.7007E-01 | -3.5096E-01 | 0 | 0 |
| 3 | 19.577 | -9.9766E-02 | -1.6081E-01 | 1.1911E+00 | -2.376E+00 | 1.9792E+00 | -6.2694E-01 | 0 |
| 5 | 20 | -9.1607E-02 | 6.3755E-02 | 8.1036E-01 | -1.9435E+00 | 1.8179E+00 | -5.6668E-01 | 0 |
| 6 | -12.747 | 4.0402E-02 | 1.6819E-01 | -1.1613E-01 | 1.3454E-01 | -1.164E-01 | 2.7107E-01 | 0 |
| 7 | -54.251 | -1.2612E-01 | -3.0836E-01 | -7.7301E-02 | 3.1938E+00 | -8.8026E+00 | 1.0096E+01 | -4.1662E+00 |
| 8 | -35.253 | -8.7208E-02 | -6.6871E-02 | -8.4036E-01 | 3.0532E+00 | -4.5465E+00 | 3.2829E+00 | -9.053E-01 |
| 9 | -58.791 | 4.3062E-01 | -8.3799E-01 | 8.5912E-01 | -6.3309E-01 | 2.6665E-01 | -5.4393E-02 | 4.2686E-03 |
| 10 | -20.629 | 2.0475E-01 | -2.4607E-01 | 1.3209E-01 | -5.9001E-02 | 2.0792E-02 | -4.1529E-03 | 3.216E-04 |
| 11 | -3.094 | -3.7261E-01 | 2.5381E-01 | -1.0149E-01 | 2.6093E-02 | -4.1748E-03 | 3.7728E-04 | -1.4697E-05 |
| 12 | -4.0273 | -1.7876E-01 | 1.112E-01 | -5.4684E-02 | 1.7576E-02 | -3.361E-03 | 3.4246E-04 | -1.4164E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.81 | mm | 0.0152 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.34 | mm | 0.0507 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 196.94 | mm | 1.58 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -17.11 | mm | 0.137 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -135.39 | mm | 1.08 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -133.915): weak element, printed radii and thickness
  too coarse to reproduce it (table gives -133.91).
