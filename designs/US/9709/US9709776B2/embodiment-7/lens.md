# Miniature camera lens, 6 elements, 5.32 mm, f/2.9

- lens: US9709776B2/embodiment-7
- source: US9709776B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.32
- f_number: 2.9
- half_field_deg: 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.32 mm at f/2.9, with a half field of 17.7 degrees.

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
- Half field: 17.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.592 | 0.865 | 1.535 / 55.8 | element 1, asphere |
| 2 | 15.551 | 0.09 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 9.569 | 0.145 | 1.633 / 23.4 | element 2, asphere |
| 5 | 2.362 | 0.369 | air | asphere |
| 6 | 312.064 | 0.342 | 1.53 / 55.8 | element 3, asphere |
| 7 | -20.665 | 0.297 | air | asphere |
| 8 | -1946.05 | 0.518 | 1.53 / 55.8 | element 4, asphere |
| 9 | -7.303 | 1.394 | air | asphere |
| 10 | 9.247 | 0.482 | 1.514 / 56.8 | element 5, asphere |
| 11 | 1.766 | 0.109 | air | asphere |
| 12 | 13.578 | 0.593 | 1.639 / 23.3 | element 6, asphere |
| 13 | -66.641 | 0.23 | air | asphere |
| 14 | infinity | 0.165 | 1.517 / 64.2 |  |
| 15 | infinity | 0.091 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.025132 | 1.0186E-02 | -7.0641E-03 | 2.9171E-02 | -2.5492E-02 | 1.4564E-02 | 0 | 0 |
| 2 | 85.297 | -1.2236E-02 | 8.8111E-03 | 4.065E-01 | -8.3341E-01 | 7.6893E-01 | -3.0796E-01 | 0 |
| 4 | 81.337 | -1.3874E-01 | 3.2515E-01 | 2.5039E-01 | -1.3843E+00 | 1.4322E+00 | -5.4095E-01 | 0 |
| 5 | -3.0776 | -6.7255E-02 | 4.3497E-01 | -1.5554E-01 | -3.3494E-01 | 1.7974E-01 | 0 | 0 |
| 6 | -90 | -3.1413E-02 | 1.1386E-01 | 2.6692E-01 | -5.6639E-01 | 4.562E-01 | -1.6375E-01 | 0 |
| 7 | -71.654 | 2.8313E-03 | 8.2738E-02 | 1.3806E-01 | -3.0693E-01 | 2.5174E-01 | -7.697E-02 | 0 |
| 8 | 90 | 1.3249E-03 | 2.343E-02 | -4.8133E-03 | -4.3114E-05 | 0 | 0 | 0 |
| 9 | 30.656 | -1.1078E-02 | 5.6798E-03 | 3.5729E-03 | 1.4912E-04 | 0 | 0 | 0 |
| 10 | -39.272 | -1.8675E-01 | -6.5742E-02 | 1.5379E-01 | -8.5753E-02 | 1.1999E-02 | 6.6836E-03 | -2.1514E-03 |
| 11 | -0.15174 | -2.5697E-01 | 6.0816E-02 | 6.4143E-02 | -6.7558E-02 | 2.7002E-02 | -5.0795E-03 | 3.6109E-04 |
| 12 | 54.004 | -6.2043E-02 | 1.3525E-01 | -9.6244E-02 | 3.5069E-02 | -7.1187E-03 | 8.1125E-04 | -5.0376E-05 |
| 13 | 90 | -3.0781E-02 | 9.0619E-02 | -6.0158E-02 | 1.953E-02 | -3.486E-03 | 3.603E-04 | -2.4081E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.32 | mm | 0.0213 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.24 | mm | 0.0259 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.99 | mm | 0.0399 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 36.58 | mm | 0.293 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.83 | mm | 0.111 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.34 | mm | 0.0347 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 17.71 | mm | 0.142 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
