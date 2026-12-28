# Miniature camera lens, 5 elements, 4.32 mm, f/2.45

- lens: US8488259B2/embodiment-1
- source: US8488259B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.32
- f_number: 2.45
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.32 mm at f/2.45, with a
half field of 32.9 degrees.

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
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.55123 | 0.69 | 1.544 / 55.9 | element 1, asphere |
| 2 | -19.4213 | -0.019 | air | asphere |
| 3 | infinity | 0.087 | air | stop |
| 4 | -18.4418 | 0.38 | 1.632 / 23.4 | element 2, asphere |
| 5 | 4.3568 | 0.139 | air | asphere |
| 6 | infinity | 0.387 | air |  |
| 7 | -3.5878 | 0.336 | 1.632 / 23.4 | element 3, asphere |
| 8 | -5.945 | -0.172 | air | asphere |
| 9 | infinity | 0.393 | air |  |
| 10 | -3.2465 | 0.883 | 1.544 / 55.9 | element 4, asphere |
| 11 | -0.72992 | -0.622 | air | asphere |
| 12 | infinity | 0.802 | air |  |
| 13 | -1.74751 | 0.4 | 1.53 / 55.8 | element 5, asphere |
| 14 | 1.48582 | 0.7 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.461 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -8.08864 | 2.46838E-01 | -2.31593E-01 | 2.01178E-01 | -1.31128E-01 | 4.10997E-02 | -1.66392E-02 |
| 2 | 1 | -1.1521E-02 | 5.4379E-02 | -2.62985E-01 | 3.97103E-01 | -3.24745E-01 | 1.07361E-01 |
| 4 | -20 | 2.97528E-02 | -1.07082E-02 | 2.77809E-01 | -9.81314E-01 | 1.42254E+00 | -7.1628E-01 |
| 5 | -1.75275 | 4.29207E-02 | 1.359E-02 | 1.28708E-01 | -3.00708E-01 | 4.47389E-01 | -1.67673E-01 |
| 7 | -45.8299 | -2.672E-01 | -1.47276E-01 | 3.66474E-01 | -4.08076E-01 | 2.87589E-01 | 0 |
| 8 | -46.7507 | -1.10874E-01 | -1.48853E-01 | 1.81931E-01 | -4.3383E-02 | 6.9553E-03 | 0 |
| 10 | 4.67284 | -2.0458E-02 | 8.12903E-02 | -2.22497E-01 | 2.99115E-01 | -1.68396E-01 | 3.55437E-02 |
| 11 | -3.27795 | -1.37386E-01 | 1.43288E-01 | -1.24426E-01 | 6.65884E-02 | -1.66803E-02 | 1.41623E-03 |
| 13 | -15.2633 | -1.65381E-02 | -2.65918E-02 | 1.20919E-02 | -8.58655E-04 | -1.94919E-04 | 2.19382E-05 |
| 14 | -16.0677 | -5.73737E-02 | 1.66625E-02 | -6.04967E-03 | 1.5E-03 | -2.17102E-04 | 1.36769E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.32 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.67 | mm | 0.0214 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.54 | mm | 0.0443 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.15 | mm | 0.121 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.54 | mm | 0.0123 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.45 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
