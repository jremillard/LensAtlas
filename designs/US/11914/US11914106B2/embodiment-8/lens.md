# Camera lens, 5 elements, 10.01 mm, f/2.45

- lens: US11914106B2/embodiment-8
- source: US11914106B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.01
- f_number: 2.45
- half_field_deg: 15.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 10.01 mm at f/2.45, with a half field of 15.9 degrees.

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
- Half field: 15.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.68 | air | stop |
| 2 | 3.003 | 1.476 | 1.545 / 56 | element 1, asphere |
| 3 | -7.603 | 0.147 | air | asphere |
| 4 | -3.237 | 1.703 | 1.584 / 28.2 | element 2, asphere |
| 5 | 14.958 | 0.123 | air | asphere |
| 6 | 2.753 | 0.706 | 1.671 / 19.5 | element 3, asphere |
| 7 | 2.227 | 0.354 | air | asphere |
| 8 | 12.645 | 0.448 | 1.671 / 19.5 | element 4, asphere |
| 9 | -43.752 | 0.131 | air | asphere |
| 10 | 7.121 | 0.632 | 1.671 / 19.5 | element 5, asphere |
| 11 | 6.393 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 2.947 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.62993 | -3.6101E-03 | -2.3788E-03 | 1.509E-03 | -7.7558E-04 | 1.6837E-04 | -1.6745E-05 | 0 |
| 3 | -18.192 | 1.9519E-02 | -7.7529E-03 | 3.9707E-03 | -1.7613E-03 | 3.3308E-04 | -2.2409E-05 | 0 |
| 4 | -1.5616 | 5.7067E-02 | -2.3009E-02 | 9.2015E-03 | -2.7153E-03 | 4.2388E-04 | -2.4486E-05 | 0 |
| 5 | -50 | 7.1156E-02 | -4.6556E-02 | 1.8718E-02 | -1.6572E-03 | -8.653E-04 | 1.7838E-04 | 0 |
| 6 | -4.6491 | 1.5087E-02 | -2.4217E-02 | 7.423E-03 | 1.943E-03 | -1.4581E-03 | 1.971E-04 | 0 |
| 7 | -1.8353 | -8.4992E-02 | 4.1756E-02 | -1.6656E-02 | 2.1842E-03 | -4.1664E-04 | 1.0871E-04 | 0 |
| 8 | 1.4743 | -9.3096E-02 | 1.0806E-01 | -5.1471E-02 | 9.4105E-03 | -3.3863E-03 | 1.3992E-03 | -1.7318E-04 |
| 9 | -29.094 | -1.5304E-01 | 2.8507E-01 | -2.1324E-01 | 9.3207E-02 | -2.5175E-02 | 3.8173E-03 | -2.3969E-04 |
| 10 | -5.676 | -1.4959E-01 | 2.4051E-01 | -2.2141E-01 | 1.2215E-01 | -3.8923E-02 | 6.517E-03 | -4.4128E-04 |
| 11 | -15.355 | -3.913E-02 | 2.8829E-02 | -2.4762E-02 | 1.3504E-02 | -4.1306E-03 | 6.5013E-04 | -4.1226E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.01 | mm | 0.04 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.16 | mm | 0.0333 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -37.61 | mm | 0.301 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.67 | mm | 0.117 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -143.17 | mm | 1.15 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
