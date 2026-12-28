# Miniature camera lens, 5 elements, 3.46 mm, f/2.25

- lens: US10222516B2/embodiment-9
- source: US10222516B2
- example: Embodiment 9, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.46
- f_number: 2.25
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Light blocking sheet, light
blocking element, optical element, imaging lens assembly and lens module". It has 5 elements and 10
aspheric surfaces. The focal length is 3.46 mm at f/2.25, with a half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.278 | air | stop |
| 2 | 1.141 | 0.487 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.509 | 0.048 | air | asphere |
| 4 | -10.898 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.965 | 0.323 | air | asphere |
| 6 | -18.414 | 0.241 | 1.639 / 23.5 | element 3, asphere |
| 7 | -24.639 | 0.52 | air | asphere |
| 8 | -93.665 | 0.473 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.365 | 0.28 | air | asphere |
| 10 | -2.725 | 0.307 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.514 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.274721 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.4401 | 2.7519E-01 | -4.6596E-02 | -1.6721E-01 | -7.5102E-02 | 1.2757E+00 | -1.8902E+00 | 0 |
| 3 | 0.14225 | -1.4417E-01 | -5.6288E-01 | 4.0542E+00 | -9.621E+00 | 9.1258E+00 | -3.1352E+00 | 0 |
| 4 | -82.89 | -1.0143E-01 | 1.5292E-01 | 2.0008E+00 | -5.3044E+00 | 4.0508E+00 | 0 | 0 |
| 5 | 26.351 | 4.5345E-02 | 5.6853E-01 | -3.6852E-01 | -2.7012E-01 | 1.3056E+00 | 0 | 0 |
| 6 | -99 | -2.9326E-01 | -3.5114E-01 | 2.1298E+00 | -5.6164E+00 | 8.3818E+00 | -4.8602E+00 | 0 |
| 7 | -89.496 | -2.7674E-01 | 3.5663E-02 | 2.2566E-01 | -6.4965E-01 | 1.2484E+00 | -6.8854E-01 | 0 |
| 8 | -99 | 7.1448E-02 | -9.1146E-02 | 1.7478E-02 | -8.6317E-02 | 6.9063E-02 | -1.4041E-02 | 0 |
| 9 | -10.52 | -1.9396E-02 | 3.8136E-01 | -5.7576E-01 | 3.8303E-01 | -1.3509E-01 | 2.4499E-02 | -1.7942E-03 |
| 10 | 0.024732 | -3.5725E-02 | 2.0099E-02 | 2.6136E-02 | -2.0246E-02 | 5.809E-03 | -7.7133E-04 | 3.9767E-05 |
| 11 | -13 | -1.1909E-01 | 6.5475E-02 | -3.0014E-02 | 8.8658E-03 | -1.5685E-03 | 1.4933E-04 | -5.7209E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.46 | mm | 0.0138 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.37 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.31 | mm | 0.0425 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -115.82 | mm | 0.927 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.54 | mm | 0.0203 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.74 | mm | 0.0139 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
