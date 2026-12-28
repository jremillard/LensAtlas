# Miniature camera lens, 5 elements, 4.32 mm, f/2.4

- lens: US8305697B1/embodiment-4
- source: US8305697B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- f_number: 2.4
- half_field_deg: 32.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.32 mm at f/2.4, with a
half field of 32.6 degrees.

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
- Half field: 32.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.29 | air | stop |
| 2 | 1.55341 | 0.603 | 1.53 / 55.8 | element 1, asphere |
| 3 | -24.2562 | 0.12 | air | asphere |
| 4 | -7.7691 | 0.25 | 1.633 / 23.4 | element 2, asphere |
| 5 | 7.7596 | 0.65 | air | asphere |
| 6 | -5.4753 | 0.487 | 1.607 / 26.6 | element 3, asphere |
| 7 | 28.5714 | 0.23 | air | asphere |
| 8 | -4.1899 | 0.836 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.96006 | 0.443 | air | asphere |
| 10 | -2.3708 | 0.659 | 1.53 / 55.8 | element 5, asphere |
| 11 | 2.3666 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.264 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.62638 | 1.93777E-01 | -1.19938E-01 | 1.08844E-01 | -7.40064E-02 | 5.55787E-02 | -3.41545E-02 |
| 3 | -50 | -2.05969E-02 | 7.87981E-02 | -1.51717E-01 | 1.75172E-01 | -1.36886E-01 | 3.95071E-02 |
| 4 | -68.8364 | -4.80949E-02 | 6.89891E-02 | 1.24355E-01 | -3.89041E-01 | 3.61311E-01 | -1.00794E-01 |
| 5 | -20 | -2.74417E-02 | 1.34861E-01 | -2.29037E-01 | 4.47172E-01 | -5.13266E-01 | 2.65741E-01 |
| 6 | -2.38568 | -2.25965E-01 | -7.42062E-02 | 1.13668E-01 | -6.2989E-02 | 7.8116E-03 | 0 |
| 7 | -17.1377 | -1.5894E-01 | -8.98736E-03 | 7.00423E-02 | -4.8823E-02 | 1.48956E-02 | 0 |
| 8 | 7.12188 | -6.896E-02 | 1.48469E-01 | -1.64819E-01 | 1.31525E-01 | -6.59902E-02 | 1.39402E-02 |
| 9 | -2.69993 | -1.07534E-01 | 1.26062E-01 | -7.16092E-02 | 2.92352E-02 | -1.03829E-02 | 1.74298E-03 |
| 10 | -7.6784 | 8.98978E-02 | -5.02752E-02 | 1.04597E-02 | -4.93041E-04 | -1.01146E-04 | 1.03193E-05 |
| 11 | -14.3268 | -1.42037E-02 | 6.75081E-03 | -3.99487E-03 | 9.22328E-04 | -9.66106E-05 | 3.83217E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0173 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.53 | mm | 0.0602 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.14 | mm | 0.0171 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.13 | mm | 0.017 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
