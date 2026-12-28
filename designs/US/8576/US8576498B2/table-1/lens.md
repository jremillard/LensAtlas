# Miniature camera lens, 5 elements, 4.16 mm, f/3.3

- lens: US8576498B2/table-1
- source: US8576498B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: 3.3
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.16 mm at f/3.3, with a half field of
30.1 degrees.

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
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.713567 | 0.567 | 1.501 / 56.4 | element 1, asphere |
| 2 | -25.930948 | 0.089 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 3.729398 | 0.345 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.539135 | 0.249 | air | asphere |
| 6 | -7.090384 | 0.947 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.775592 | 0.308 | air | asphere |
| 8 | 100 | 0.3 | 1.634 / 23.8 | element 4, asphere |
| 9 | 160.236834 | 0.576 | air | asphere |
| 10 | 10.289682 | 0.719 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.735935 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.904069 | 8.57356E-03 | 2.08151E-02 | -1.64952E-02 | 4.17866E-02 | -1.53887E-02 | 0 | 0 |
| 2 | 20 | 3.14879E-02 | 4.83939E-02 | -2.79857E-02 | -1.61557E-01 | 1.78708E-01 | 0 | 0 |
| 4 | -6.76401 | -1.33083E-01 | 1.09647E-01 | -2.52001E-01 | 9.79423E-02 | 6.82109E-02 | 0 | 0 |
| 5 | 0.140445 | -1.6638E-01 | 9.27633E-02 | -9.45802E-02 | -7.84081E-02 | 2.17772E-01 | 0 | 0 |
| 6 | 14.0884 | -7.29051E-02 | -2.22736E-01 | 6.33991E-01 | -1.60572E+00 | 1.09256E+00 | 0 | 0 |
| 7 | -1.34202 | -1.28004E-01 | -4.62429E-02 | 1.77378E-02 | 2.89116E-03 | -3.02972E-02 | 0 | 0 |
| 8 | -100 | -3.10278E-02 | -6.90559E-02 | 7.79599E-02 | -2.02773E-02 | -1.2108E-02 | 6.54156E-03 | 0 |
| 9 | 100 | -1.50569E-02 | -3.78177E-02 | 7.14367E-02 | -4.66E-02 | 1.2413E-02 | -6.52488E-04 | 0 |
| 10 | 0.850521 | -2.72257E-01 | 6.26001E-02 | 1.25585E-02 | -9.07807E-03 | -3.42448E-03 | 6.53605E-06 | 1.64052E-04 |
| 11 | -7.15144 | -1.14728E-01 | 3.842E-02 | -9.14179E-03 | 7.12124E-04 | 5.76463E-05 | -1.98624E-05 | 1.43258E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.0166 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.23 | mm | 0.0258 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.21 | mm | 0.0337 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 418.77 | mm | 3.35 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
