# Miniature camera lens, 5 elements, 6.36 mm, f/2.82

- lens: US9864165B2/embodiment-10
- source: US9864165B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.36
- f_number: 2.82
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 6.36 mm at f/2.82, with a half field of 24.5 degrees.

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
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.637 | 0.89 | 1.544 / 55.9 | element 1, asphere |
| 2 | -21.736 | 0.014 | air | asphere |
| 3 | infinity | 0.036 | air | stop |
| 4 | -31.605 | 0.3 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.676 | 0.528 | air | asphere |
| 6 | 6.34 | 0.486 | 1.639 / 23.5 | element 3, asphere |
| 7 | -97.8 | 0.493 | air | asphere |
| 8 | -4.862 | 0.35 | 1.544 / 55.9 | element 4, asphere |
| 9 | -100 | 1.223 | air | asphere |
| 10 | -3.279 | 0.513 | 1.535 / 55.7 | element 5, asphere |
| 11 | -9.921 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.497 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.5537 | 1.3003E-01 | -7.4036E-02 | 8.2801E-02 | -8.3011E-02 | 4.8431E-02 | -1.2399E-02 |
| 2 | 10.013 | -1.1465E-01 | 3.9974E-01 | -7.9575E-01 | 9.6617E-01 | -6.1874E-01 | 1.5507E-01 |
| 4 | 69.603 | -1.841E-01 | 6.2294E-01 | -1.1671E+00 | 1.4533E+00 | -9.843E-01 | 2.659E-01 |
| 5 | 5.1169 | -1.3757E-01 | 3.5013E-01 | -6.001E-01 | 8.7491E-01 | -7.2029E-01 | 2.1608E-01 |
| 6 | -24.36 | -6.2069E-02 | 6.0099E-02 | 1.1507E-01 | -8.48E-02 | 1.0786E-02 | 0 |
| 7 | 90 | -1.031E-01 | 1.1527E-01 | -1.8153E-02 | 9.5627E-02 | -5.718E-02 | 0 |
| 8 | 15.389 | -2.1835E-01 | 9.8591E-02 | 1.5329E-01 | -1.589E-01 | 5.4126E-02 | -9.306E-03 |
| 9 | -8.3513 | -1.3284E-01 | 9.4205E-02 | 3.1151E-02 | -5.951E-02 | 2.2742E-02 | -2.9069E-03 |
| 10 | 0.90509 | -6.1503E-02 | 3.2047E-02 | -5.0339E-03 | -2.8861E-04 | 2.3711E-04 | -2.125E-05 |
| 11 | 9.4081 | -7.1742E-02 | 3.2444E-02 | -1.1851E-02 | 2.9732E-03 | -4.8532E-04 | 3.6592E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.36 | mm | 0.0254 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.85 | mm | 0.0308 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.34 | mm | 0.0747 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.4 | mm | 0.0752 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.41 | mm | 0.0753 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
