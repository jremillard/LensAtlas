# Miniature camera lens, 5 elements, 4.97 mm, f/2.45

- lens: US8345358B2/embodiment-3
- source: US8345358B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.97
- f_number: 2.45
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image-capturing optical lens
assembly". It has 5 elements and 8 aspheric surfaces. The focal length is 4.97 mm at f/2.45, with a
half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9031 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.52719 | 2.625 | air | asphere |
| 3 | 5.8436 | 0.731 | 1.544 / 55.9 | element 2, asphere |
| 4 | 39.5257 | 0.087 | air | asphere |
| 5 | infinity | 0.265 | air | stop |
| 6 | 5.106 | 1.985 | 1.62 / 60.3 | element 3 |
| 7 | -5.106 | 0.558 | air |  |
| 8 | 6.1171 | 0.379 | 1.65 / 21.4 | element 4, asphere |
| 9 | 2.26093 | 0.273 | air | asphere |
| 10 | 15.5182 | 0.761 | 1.544 / 55.9 | element 5, asphere |
| 11 | -6.84 | 3 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 2.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -9.67365 | 2.98561E-03 | 1.04816E-04 | -3.37644E-05 | 1.10343E-06 | 0 | 0 |
| 2 | -1.68564 | 2.3859E-02 | 3.86679E-03 | -3.41349E-04 | 1.58511E-04 | 0 | 0 |
| 3 | 0.167011 | -4.08657E-03 | 2.454E-03 | -7.78605E-04 | 1.68737E-04 | 0 | 0 |
| 4 | 99 | -7.00761E-03 | 2.14683E-03 | -7.24526E-04 | 1.84945E-04 | 0 | 0 |
| 8 | -94.1194 | -4.55826E-02 | 7.60709E-03 | -8.04223E-04 | 2.92612E-05 | 1.0302E-05 | -4.43366E-07 |
| 9 | -9.75135 | -2.01345E-02 | 2.30888E-03 | 9.26813E-04 | -9.83143E-05 | 0 | 0 |
| 10 | -1 | -1.5832E-02 | 5.8029E-03 | 5.16494E-04 | -1.39156E-04 | 0 | 0 |
| 11 | -50.429 | -1.32994E-02 | 7.71855E-03 | -5.14221E-04 | -1.72975E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.97 | mm | 0.0199 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.98 | mm | 0.0398 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.51 | mm | 0.1 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.45 | mm | 0.0356 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.74 | mm | 0.0459 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.83 | mm | 0.0706 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
