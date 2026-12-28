# Miniature camera lens, 6 elements, 4.2 mm, f/2.02

- lens: US9448385B2/embodiment-4
- source: US9448385B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 2.02
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.2 mm at f/2.02, with a half field
of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.32 | air | stop |
| 2 | 1.764 | 0.652 | 1.572 / 54.5 | element 1, asphere |
| 3 | -217.526 | 0.069 | air | asphere |
| 4 | -15.967 | 0.24 | 1.633 / 23.4 | element 2, asphere |
| 5 | 4.515 | 0.405 | air | asphere |
| 6 | 12.096 | 0.444 | 1.607 / 26.6 | element 3, asphere |
| 7 | -23.625 | 0.275 | air | asphere |
| 8 | -2.947 | 0.818 | 1.555 / 55 | element 4, asphere |
| 9 | -1.562 | 0.05 | air | asphere |
| 10 | 3.292 | 0.349 | 1.607 / 26.6 | element 5, asphere |
| 11 | 1.719 | 0.401 | air | asphere |
| 12 | 3.33 | 0.548 | 1.555 / 55 | element 6, asphere |
| 13 | 1.698 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.22999 | -9.0977E-03 | 3.2463E-02 | -8.968E-02 | 1.0722E-01 | -5.9668E-02 | 6.6019E-03 | 0 |
| 3 | -10 | -1.1197E-02 | -6.4799E-02 | 2.5323E-01 | -3.6225E-01 | 2.0672E-01 | -4.2545E-02 | 0 |
| 4 | 3 | -1.856E-02 | -1.7301E-02 | 2.7812E-01 | -4.8153E-01 | 3.3326E-01 | -7.7692E-02 | 0 |
| 5 | -7.1362 | -7.9207E-04 | 1.8083E-02 | 8.495E-02 | -1.4699E-01 | 7.3024E-02 | 1.6523E-02 | 0 |
| 6 | -1 | -1.3379E-01 | 2.3793E-01 | -1.0427E+00 | 2.1699E+00 | -2.6051E+00 | 1.6304E+00 | -3.9106E-01 |
| 7 | -1 | -8.0079E-02 | 1.2832E-01 | -3.7413E-01 | 5.385E-01 | -4.5273E-01 | 2.0713E-01 | -3.6385E-02 |
| 8 | -3.1591 | 3.9653E-03 | 5.3956E-02 | -4.0851E-02 | 1.5224E-02 | -1.9755E-03 | -8.1107E-05 | 0 |
| 9 | -1.9709 | 1.708E-02 | -9.3904E-03 | 1.3557E-03 | 1.8178E-02 | -1.352E-02 | 3.6934E-03 | -3.6323E-04 |
| 10 | -3.8639 | -1.0241E-01 | 2.4761E-02 | -1.0087E-02 | 1.4849E-03 | -1.1813E-04 | 3.4229E-05 | 0 |
| 11 | -7.387 | -5.1948E-02 | 3.6583E-03 | 4.0538E-03 | -3.3445E-03 | 1.1221E-03 | -1.6824E-04 | 9.3141E-06 |
| 12 | -1.2293 | -2.0811E-01 | 8.7805E-02 | -2.3752E-02 | 4.8686E-03 | -6.9359E-04 | 5.7699E-05 | -2.0571E-06 |
| 13 | -6.0952 | -1.063E-01 | 4.6673E-02 | -1.6421E-02 | 4.0564E-03 | -6.1875E-04 | 5.1247E-05 | -1.7407E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.54 | mm | 0.0443 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.24 | mm | 0.106 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.95 | mm | 0.0396 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.47 | mm | 0.0518 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.09 | mm | 0.0567 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
