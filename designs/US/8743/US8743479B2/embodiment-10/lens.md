# Miniature camera lens, 5 elements, 2.72 mm, f/2.07

- lens: US8743479B2/embodiment-10
- source: US8743479B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.72
- f_number: 2.07
- half_field_deg: 39.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.72 mm at f/2.07, with a
half field of 39.7 degrees.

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
- Half field: 39.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.119 | air | stop |
| 2 | 1.52111 | 0.375 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.8527 | 0.198 | air | asphere |
| 4 | 2.77951 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.31382 | 0.081 | air | asphere |
| 6 | 2.48789 | 0.34 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.9319 | 0.35 | air | asphere |
| 8 | -0.71179 | 0.269 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.77103 | 0.03 | air | asphere |
| 10 | 1.09939 | 0.586 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.03029 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.585 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2903 | -1.24445E-02 | 4.02539E-02 | -2.70521E-01 | 4.8769E-01 | -8.7486E-01 | 8.49751E-02 | 0 |
| 3 | -9.17947 | -1.79935E-01 | 1.26443E-01 | -5.28797E-01 | 2.38249E-02 | -5.20547E-02 | -1.1916E-01 | 0 |
| 4 | -19.0758 | -5.35327E-01 | 7.22044E-01 | -1.7307E+00 | 1.23283E+00 | -2.3084E-01 | 7.98105E-02 | 0 |
| 5 | -10.9932 | -2.38148E-01 | 4.03886E-01 | -5.69352E-01 | -8.76667E-03 | -4.27369E-02 | 3.41378E-04 | 0 |
| 6 | -29.6123 | -1.27335E-01 | 6.5222E-02 | 5.21279E-01 | -5.41786E-01 | -1.73783E+00 | 3.03029E+00 | -1.79891E+00 |
| 7 | -7.96012 | -9.56116E-02 | -7.49955E-02 | 4.14358E-02 | 5.92591E-01 | -5.43398E-01 | -4.38188E-02 | 0 |
| 8 | -3.93249 | 8.1973E-02 | -7.68706E-01 | 1.39921E+00 | -1.06005E+00 | 1.94314E-01 | 4.13561E-01 | -3.49791E-01 |
| 9 | -0.719803 | 3.85786E-01 | -3.46785E-01 | 1.60241E-01 | 2.32498E-01 | -1.10209E-01 | -1.53509E-01 | 1.20701E-01 |
| 10 | -5.2452 | -1.45379E-01 | 9.23421E-02 | -6.52608E-02 | 9.03903E-03 | 5.31922E-03 | -4.98511E-04 | -2.40622E-04 |
| 11 | -5.25486 | -7.10028E-02 | 2.75651E-02 | -1.85563E-02 | 5.98868E-03 | -9.74003E-04 | 6.75367E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.72 | mm | 0.0109 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.37 | mm | 0.035 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.16 | mm | 0.0333 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 29.78 | mm | 0.238 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 15.15 | mm | 0.121 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
