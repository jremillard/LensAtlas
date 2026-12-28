# Miniature camera lens, 5 elements, 3.29 mm, f/2.45

- lens: US8736977B2/embodiment-10
- source: US8736977B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.29
- f_number: 2.45
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.29 mm at f/2.45, with a
half field of 34.3 degrees.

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
- Half field: 34.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.213 | air | stop |
| 2 | 1.12309 | 0.49 | 1.544 / 55.9 | element 1, asphere |
| 3 | 38.6144 | 0.106 | air | asphere |
| 4 | -2.94154 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | -100 | 0.346 | air | asphere |
| 6 | -16.6072 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 7 | -100 | 0.254 | air | asphere |
| 8 | -1.72457 | 0.538 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.73744 | 0.269 | air | asphere |
| 10 | -5.3511 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.12531 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.38663 | 4.78556E-01 | -5.27347E-01 | 6.40126E-01 | -2.56437E-02 | -5.19251E-01 | -3.31404E-01 |
| 3 | -1 | -3.36343E-02 | 1.42538E-01 | -6.66334E-01 | 1.28764E+00 | -3.04364E+00 | 2.22908E+00 |
| 4 | -40.8316 | -5.80209E-02 | 3.15133E-01 | 3.30579E-01 | -4.36423E+00 | 7.91997E+00 | -4.23425E+00 |
| 5 | -1 | 1.58611E-01 | 1.01473E-01 | 3.48469E-01 | -2.05743E+00 | 2.84703E+00 | 5.61982E-01 |
| 6 | -50 | -4.18885E-01 | -4.10713E-01 | 9.67847E-01 | -1.31361E+00 | 3.66405E-01 | 0 |
| 7 | -1 | -3.19619E-01 | -1.93207E-01 | 4.42386E-01 | -2.52851E-01 | 2.473E-01 | 0 |
| 8 | 1.76483 | 3.18962E-02 | 2.27647E-01 | -7.99482E-01 | 1.50186E+00 | -1.11194E+00 | 3.08229E-01 |
| 9 | -3.38233 | -1.97454E-01 | 3.73002E-01 | -4.24704E-01 | 3.28459E-01 | -1.18902E-01 | 9.30162E-03 |
| 10 | -90.1868 | -5.06295E-02 | -5.20851E-02 | 4.15798E-02 | -4.96994E-03 | -1.71257E-03 | 3.54485E-04 |
| 11 | -10.2738 | -1.13655E-01 | 4.23975E-02 | -1.95971E-02 | 6.88233E-03 | -1.56563E-03 | 1.68485E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.29 | mm | 0.0132 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.12 | mm | 0.017 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.74 | mm | 0.0379 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -31.16 | mm | 0.249 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.99 | mm | 0.0159 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.68 | mm | 0.0134 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
