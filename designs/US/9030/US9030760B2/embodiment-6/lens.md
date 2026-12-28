# Miniature camera lens, 4 elements, 1.66 mm, f/2.65

- lens: US9030760B2/embodiment-6
- source: US9030760B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.66
- f_number: 2.65
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 4 elements and 8 aspheric surfaces. The focal length is 1.66 mm at f/2.65, with a half field of
36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop |
| 2 | 0.89 | 0.259 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.18 | 0.121 | air | asphere |
| 4 | 3.723 | 0.19 | 1.608 / 25.7 | element 2, asphere |
| 5 | 1.103 | 0.088 | air | asphere |
| 6 | 4.546 | 0.677 | 1.525 / 56.4 | element 3, asphere |
| 7 | -0.256 | 0.028 | air | asphere |
| 8 | -1.935 | 0.19 | 1.558 / 46.2 | element 4, asphere |
| 9 | 0.325 | 0.4 | air | asphere |
| 10 | infinity | 0.1 | 1.491 / 52.6 |  |
| 11 | infinity | 0.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.4413 | -1.5476E-01 | -1.2559E+00 | 1.1844E+00 | 6.6826E+01 | -8.9688E+02 | 2.1219E+03 | 0 |
| 3 | 9.6889 | -9.0463E-01 | -1.1995E+01 | 1.8869E+02 | -1.9564E+03 | 8.3787E+03 | -1.4511E+04 | 0 |
| 4 | 20.844 | -3.3242E+00 | -1.0345E+00 | -8.8534E+01 | 4.2888E+02 | -9.5912E+02 | 0 | 0 |
| 5 | -2.4452 | -1.9652E+00 | 6.9131E+00 | -5.1365E+01 | 1.5861E+02 | -1.5686E+02 | 0 | 0 |
| 6 | 15.543 | -5.5627E-01 | 1.7635E+01 | -1.5371E+02 | 8.0721E+02 | -2.6626E+03 | 4.9537E+03 | -3.9674E+03 |
| 7 | -3.9581 | -3.1022E+00 | 3.2599E+01 | -2.1799E+02 | 8.77E+02 | -1.8841E+03 | 2.0125E+03 | -8.459E+02 |
| 8 | -55.763 | 1.1786E+00 | -1.0547E+01 | 3.8772E+01 | -8.0404E+01 | 9.9742E+01 | -6.7603E+01 | 1.855E+01 |
| 9 | -7.4647 | -2.6943E-01 | -3.4466E-01 | 1.4164E+00 | -1.6777E+00 | 2.9913E-01 | 8.8774E-01 | -4.9824E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.66 | mm | 0.00664 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.65 | mm | 0.0212 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.49 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.48 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
