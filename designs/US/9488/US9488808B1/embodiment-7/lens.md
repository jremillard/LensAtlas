# Miniature camera lens, 6 elements, 5.92 mm, f/2.7

- lens: US9488808B1/embodiment-7
- source: US9488808B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.92
- f_number: 2.7
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.92 mm at f/2.7, with a half field of 25.7 degrees.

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
- Half field: 25.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.678 | 0.923 | 1.544 / 55.9 | element 1, asphere |
| 2 | 60.373 | 0.02 | air | asphere |
| 3 | 17.5 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 4 | 3.599 | 0.151 | air | asphere |
| 5 | infinity | 0.108 | air | stop |
| 6 | 10.602 | 0.509 | 1.65 / 21.4 | element 3, asphere |
| 7 | 10.25 | 0.156 | air | asphere |
| 8 | -9.58 | 0.358 | 1.544 / 55.9 | element 4, asphere |
| 9 | 13.294 | 0.322 | air | asphere |
| 10 | 4.35 | 0.328 | 1.639 / 23.5 | element 5, asphere |
| 11 | 7.201 | 1.552 | air | asphere |
| 12 | -2.683 | 0.439 | 1.535 / 55.7 | element 6, asphere |
| 13 | -8.057 | 0.2 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.0017 | 1.5289E-01 | -9.5741E-02 | 6.3085E-02 | -2.3209E-02 | -1.9663E-04 | 1.3046E-03 | 0 |
| 2 | -25.214 | -1.1422E-01 | 3.4446E-01 | -5.2642E-01 | 4.1068E-01 | -1.5993E-01 | 2.4861E-02 | 0 |
| 3 | 88.296 | -1.5622E-01 | 5.3177E-01 | -7.616E-01 | 6.1589E-01 | -2.5519E-01 | 4.0175E-02 | 0 |
| 4 | 7.943 | -1.337E-01 | 3.573E-01 | -3.7104E-01 | 2.3613E-01 | 9.7561E-02 | -1.4707E-01 | 0 |
| 6 | -74.486 | -1.3215E-01 | 2.0105E-01 | -2.4703E-02 | 1.1372E-02 | -1.9883E-03 | -2.1109E-02 | 0 |
| 7 | 85.444 | -1.9751E-01 | 3.1936E-01 | -1.5359E-01 | -6.1386E-02 | 2.369E-01 | -1.353E-01 | 0 |
| 8 | -84.656 | -1.9802E-01 | 4.8022E-01 | -5.572E-01 | 2.7995E-01 | 3.654E-02 | -5.0443E-02 | 0 |
| 9 | -17.966 | -1.1518E-01 | 4.1081E-01 | -5.5767E-01 | 4.0188E-01 | -1.5265E-01 | 2.5176E-02 | 0 |
| 10 | -6.2768 | -1.8892E-01 | 1.7371E-01 | -9.3445E-02 | 2.6532E-02 | -3.0836E-03 | -3.8116E-04 | 0 |
| 11 | -4.5916 | -1.2739E-01 | 9.3786E-02 | -5.5451E-02 | 3.3766E-02 | -1.51E-02 | 3.5301E-03 | -3.3843E-04 |
| 12 | 0.14708 | -1.0821E-01 | 1.0694E-01 | -6.119E-02 | 1.9177E-02 | -2.9566E-03 | 1.9341E-04 | -2.3956E-06 |
| 13 | -6.8796 | -1.2476E-01 | 9.0623E-02 | -4.0519E-02 | 9.7488E-03 | -1.197E-03 | 4.7192E-05 | 2.1709E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.92 | mm | 0.0237 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.15 | mm | 0.0252 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.02 | mm | 0.0562 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1105.18 | mm | 8.84 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.18 | mm | 0.0814 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.45 | mm | 0.132 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.74 | mm | 0.0619 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
