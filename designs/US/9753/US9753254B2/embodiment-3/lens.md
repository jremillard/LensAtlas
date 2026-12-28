# Miniature camera lens, 4 elements, 6.63 mm, f/2.8

- lens: US9753254B2/embodiment-3
- source: US9753254B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.63
- f_number: 2.8
- half_field_deg: 19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 6.63 mm at f/2.8, with a half field of 19 degrees.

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
- Half field: 19.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.309 | 0.926 | 1.544 / 55.9 | element 1, asphere |
| 2 | -7.83 | 0.05 | air | asphere |
| 3 | infinity | 0.368 | air | stop |
| 4 | -1.502 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | -3.965 | 0.942 | air | asphere |
| 6 | 4.728 | 0.514 | 1.639 / 23.5 | element 3, asphere |
| 7 | 19.153 | 2.096 | air | asphere |
| 8 | 4.691 | 0.316 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.308 | 0.4 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.2 |  |
| 11 | infinity | 0.537 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.3189 | 2.1314E-02 | 1.4089E-03 | -5.2481E-03 | 4.0521E-03 | -1.2868E-03 | 0 |
| 2 | -17.629 | 1.0936E-02 | -6.7941E-03 | 7.633E-03 | -6.2883E-03 | 1.2659E-03 | 0 |
| 4 | -0.54266 | 3.5072E-01 | -3.5741E-01 | 3.3818E-01 | -2.1239E-01 | 5.9411E-02 | 0 |
| 5 | -52.645 | 1.7018E-01 | -1.367E-01 | 8.1185E-02 | -2.6833E-02 | -7.4235E-03 | 7.2199E-03 |
| 6 | -7.3677 | -4.3495E-02 | -1.0826E-02 | -2.3447E-03 | -1.046E-03 | -1.9758E-04 | -5.4218E-04 |
| 7 | -90 | -4.2313E-02 | -5.0548E-03 | -2.5175E-03 | 3.9793E-04 | -4.454E-04 | 6.5017E-05 |
| 8 | -90 | -1.0346E-01 | -7.1745E-03 | 9.182E-03 | -2.3043E-03 | 3.6738E-04 | -1.7376E-05 |
| 9 | -14.795 | -6.9766E-02 | 2.5313E-05 | 3.9498E-03 | -8.3433E-04 | 9.2321E-05 | -4.2897E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.63 | mm | 0.0265 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.39 | mm | 0.0271 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.94 | mm | 0.0315 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.69 | mm | 0.0775 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.76 | mm | 0.0701 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
