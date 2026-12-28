# Miniature camera lens, 5 elements, 4.1 mm, f/2.7

- lens: US8896936B2/embodiment-2
- source: US8896936B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2.7
- half_field_deg: 31.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.1 mm at f/2.7, with a
half field of 31.9 degrees.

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
- Half field: 31.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.698 | 0.721 | 1.544 / 55.9 | element 1, asphere |
| 2 | -14.913 | -0.043 | air | asphere |
| 3 | infinity | 0.123 | air | stop |
| 4 | -1.521 | 0.295 | 1.634 / 23.8 | element 2, asphere |
| 5 | -3.483 | 0.117 | air | asphere |
| 6 | 1.543 | 0.347 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.05 | 1.073 | air | asphere |
| 8 | -0.412 | 0.251 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.585 | 0.05 | air | asphere |
| 10 | -66.667 | 0.974 | 1.544 / 55.9 | element 5, asphere |
| 11 | -4.62 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.356 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.69679 | -5.2061E-02 | -4.8844E-02 | -8.8336E-02 | -8.2369E-02 | 7.0158E-02 | 0 | 0 |
| 2 | 0 | -1.1815E-01 | -7.259E-02 | 2.9015E-02 | 1.2138E-02 | -1.0241E-02 | 0 | 0 |
| 4 | -8.7459 | 1.7669E-01 | 6.851E-02 | -8.6056E-02 | -8.8545E-03 | 6.0732E-02 | 0 | 0 |
| 5 | -11.698 | 1.0864E-01 | 3.3808E-01 | -3.3557E-01 | -1.4004E-03 | 5.7163E-02 | 0 | 0 |
| 6 | -12.478 | -5.0217E-02 | -2.3626E-02 | 2.4444E-02 | 1.0214E-01 | -5.3418E-02 | 1.1652E-02 | -4.9166E-02 |
| 7 | -29.198 | -1.0351E-01 | -2.1252E-02 | 4.3833E-02 | 1.6272E-02 | 8.7109E-02 | 0 | 0 |
| 8 | -1.1045 | 2.3654E-01 | -1.393E-01 | -1.1795E-01 | 3.3721E-02 | 5.6315E-02 | 0 | 0 |
| 9 | -1.1803 | 1.7103E-01 | 5.9139E-03 | -4.8844E-03 | -6.8777E-03 | 1.0131E-03 | 0 | 0 |
| 10 | 0 | -6.4772E-02 | 1.1928E-02 | -1.1672E-03 | 2.4407E-04 | -1.1024E-05 | 0 | 0 |
| 11 | 0.47491 | -2.5729E-02 | -2.878E-03 | 3.2334E-04 | 1.5446E-04 | -8.8322E-05 | 1.2148E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.52 | mm | 0.0362 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.37 | mm | 0.035 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.07 | mm | 0.0726 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
