# Miniature camera lens, 5 elements, 4.4 mm, f/2.45

- lens: US8456757B2/table-1
- source: US8456757B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.4
- f_number: 2.45
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 4.4 mm at f/2.45, with a
half field of 33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.51904 | 0.669 | 1.544 / 55.9 | element 1, asphere |
| 2 | 118.96 | 0.047 | air | asphere |
| 3 | infinity | 0.063 | air | stop |
| 4 | -3.2907 | 0.28 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.3459 | 0.073 | air | asphere |
| 6 | 1.31585 | 0.327 | 1.634 / 23.8 | element 3, asphere |
| 7 | 1.93701 | 0.827 | air | asphere |
| 8 | -5.4928 | 0.725 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.07781 | 0.345 | air | asphere |
| 10 | -1.11594 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | -24.2542 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.692979 | 1.63664E-02 | 9.69131E-03 | -3.27472E-02 | 3.55548E-02 | -2.56738E-02 | 0 |
| 2 | -1 | 3.91764E-02 | -1.08401E-01 | 9.52113E-02 | -6.3605E-02 | 1.58312E-02 | 0 |
| 4 | -51.2353 | 1.61879E-01 | -1.79929E-01 | 1.7139E-01 | -7.0995E-02 | 1.15627E-02 | 0 |
| 5 | -90 | 2.29029E-01 | -1.09121E-01 | 5.53679E-02 | 1.14105E-01 | -6.75654E-02 | 0 |
| 6 | -10.3531 | 7.26139E-02 | -1.67768E-01 | 8.251E-02 | -5.76498E-04 | 0 | 0 |
| 7 | -6.13281 | 2.87972E-03 | -3.55527E-02 | -2.84764E-02 | 2.79156E-02 | 1.23882E-02 | -1.12346E-02 |
| 8 | -2.86502 | -9.4912E-02 | 1.70602E-02 | 1.83698E-02 | -1.19666E-02 | -7.8123E-04 | 5.1232E-04 |
| 9 | -0.827678 | 8.02609E-02 | -4.16551E-02 | 3.83033E-02 | -8.60525E-03 | -2.83084E-04 | 5.79988E-05 |
| 10 | -2.22242 | 9.45058E-02 | -3.37171E-02 | 6.94329E-03 | -7.22666E-04 | 2.24934E-05 | -8.50653E-08 |
| 11 | -1 | 1.02039E-02 | -1.46765E-02 | 3.03132E-03 | -2.76994E-04 | -1.9289E-05 | 4.01424E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.82 | mm | 0.0226 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.57 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.37 | mm | 0.043 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
