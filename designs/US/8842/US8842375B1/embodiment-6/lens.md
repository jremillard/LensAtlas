# Miniature camera lens, 5 elements, 3.92 mm, f/2

- lens: US8842375B1/embodiment-6
- source: US8842375B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.92 mm at f/2, with a half field of
38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.769 | 0.583 | 1.555 / 56.5 | element 1, asphere |
| 2 | 4.106 | 0.107 | air | asphere |
| 3 | infinity | 0.28 | air | stop |
| 4 | 2.512 | 0.251 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.827 | 0.167 | air | asphere |
| 6 | 37.181 | 0.667 | 1.555 / 56.5 | element 3, asphere |
| 7 | -1.989 | 0.18 | air | asphere |
| 8 | -1.372 | 0.381 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.152 | 0.233 | air | asphere |
| 10 | 2.5 | 1.122 | 1.555 / 56.5 | element 5, asphere |
| 11 | 1.714 | 0.649 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.335 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.4407 | 7.9605E-02 | -1.1558E-02 | 1.9594E-02 | -3.1238E-02 | 3.1744E-02 | -1.2319E-02 | 0 |
| 2 | -2.0197 | -1.65E-02 | -2.0411E-02 | 7.1979E-02 | -1.0553E-01 | 6.0794E-02 | -1.3485E-02 | 0 |
| 4 | -18.201 | -5.5316E-02 | -1.4829E-01 | -2.4625E-02 | 1.5455E-01 | -1.2604E-01 | 3.8939E-02 | 0 |
| 5 | 1.1217 | -1.6565E-01 | 2.623E-02 | -1.5181E-01 | 2.55E-01 | -2.0419E-01 | 5.68E-02 | 0 |
| 6 | -1 | 9.9478E-03 | 2.3694E-02 | 6.293E-02 | -7.0981E-02 | 1.4222E-02 | 2.3302E-03 | 0 |
| 7 | -10.979 | -1.3139E-01 | -6.5868E-02 | 2.4238E-01 | -1.1641E-01 | 1.4057E-02 | 7.1869E-04 | 0 |
| 8 | -4.1469 | 2.7484E-03 | -4.2715E-01 | 8.7541E-01 | -6.6035E-01 | 2.3115E-01 | -3.1871E-02 | 0 |
| 9 | -10.893 | -2.7729E-01 | 2.1623E-01 | -8.4024E-02 | 4.2296E-02 | -1.514E-02 | 1.9338E-03 | 0 |
| 10 | -11.573 | -2.9303E-01 | 1.8984E-01 | -8.7357E-02 | 2.5968E-02 | -3.835E-03 | 1.7785E-04 | 5.8018E-06 |
| 11 | -0.61914 | -1.7867E-01 | 7.1071E-02 | -2.3459E-02 | 5.1339E-03 | -7.151E-04 | 5.6591E-05 | -1.9611E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.14 | mm | 0.0411 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.24 | mm | 0.0979 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.42 | mm | 0.0274 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.3 | mm | 0.0584 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.03 | mm | 0.16 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
