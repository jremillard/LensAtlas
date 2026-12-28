# Miniature camera lens, 6 elements, 2.83 mm, f/2.5

- lens: US9256054B2/embodiment-5
- source: US9256054B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.5
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 2.83 mm at f/2.5,
with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.21 | 0.349 | 1.514 / 56.8 | element 1, asphere |
| 2 | 1.204 | 0.11 | air | asphere |
| 3 | infinity | -0.03 | air | stop |
| 4 | 1.253 | 0.359 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.003 | 0.05 | air | asphere |
| 6 | 5.208 | 0.238 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.93 | 0.126 | air | asphere |
| 8 | 2.971 | 0.25 | 1.544 / 55.9 | element 4, asphere |
| 9 | 20.164 | 0.306 | air | asphere |
| 10 | -148.368 | 0.235 | 1.64 / 23.3 | element 5, asphere |
| 11 | 37.652 | 0.133 | air | asphere |
| 12 | 1.131 | 0.436 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.87 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.14455 | -7.4529E-02 | 2.4281E-01 | -9.7674E-01 | 1.5557E+00 | -1.052E-02 | -1.7343E+00 | 0 |
| 2 | -1.405 | -1.6598E-01 | -3.3473E-01 | 5.8817E-01 | -1.4064E+00 | -7.4048E+00 | 9.3588E+00 | 0 |
| 4 | -2.0799 | -1.2951E-01 | -2.2297E-01 | -1.1745E+00 | -1.5924E+00 | 1.4306E+00 | -1.1443E+01 | 0 |
| 5 | -29.234 | -3.4622E-01 | 4.9113E-01 | -3.9583E+00 | 1.8404E+00 | 8.2764E+00 | -4.6942E+00 | 0 |
| 6 | 4.0706 | -6.2454E-01 | 1.1132E+00 | -1.4033E+00 | -3.7761E+00 | 1.8735E+01 | -1.7499E+01 | 0 |
| 7 | -69.438 | -1.0534E-01 | 1.0788E-01 | -1.4487E+00 | 9.4391E+00 | -2.0111E+01 | 1.2839E+01 | 0 |
| 8 | 13.38 | -1.2007E-01 | -1.0428E+00 | 4.513E+00 | -1.0438E+01 | -6.5589E-01 | 3.3589E+01 | -3.7639E+01 |
| 9 | -7.6604 | 4.0322E-02 | -7.6629E-01 | 2.5959E+00 | -5.3092E+00 | 4.8891E+00 | -1.4367E+00 | 0 |
| 10 | -50 | 2.5459E-01 | -1.3752E+00 | 5.118E+00 | -1.8889E+01 | 3.8222E+01 | -3.9133E+01 | 1.5601E+01 |
| 11 | -25.5 | -2.7575E-01 | 1.7027E+00 | -5.5676E+00 | 8.9698E+00 | -8.082E+00 | 3.8347E+00 | -7.3484E-01 |
| 12 | -12.867 | -4.6077E-01 | 2.7997E-01 | -6.9088E-02 | 1.6642E-03 | 3.978E-03 | -5.9331E-04 | -9.6263E-05 |
| 13 | -5.9134 | -2.3826E-01 | 1.2E-01 | -4.1027E-02 | 5.5223E-03 | 1.965E-04 | -6.2353E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 25.33 | mm | 0.203 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.68 | mm | 0.0294 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.91 | mm | 0.0873 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.37 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -46.92 | mm | 0.375 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -16.89 | mm | 0.135 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
