# Miniature camera lens, 5 elements, 5.53 mm, f/3.1

- lens: US9864171B2/embodiment-11
- source: US9864171B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.53
- f_number: 3.1
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.53 mm at f/3.1, with a half field of 23.5 degrees.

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
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.63 | 0.708 | 1.544 / 55.9 | element 1, asphere |
| 2 | 45.16 | 0.073 | air | asphere |
| 3 | infinity | 0.075 | air | stop |
| 4 | 6.974 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.346 | 0.339 | air | asphere |
| 6 | 7.299 | 0.602 | 1.639 / 23.5 | element 3, asphere |
| 7 | 10.878 | 1.007 | air | asphere |
| 8 | 4.137 | 0.529 | 1.535 / 55.7 | element 4, asphere |
| 9 | 1.999 | 0.238 | air | asphere |
| 10 | -17.715 | 0.84 | 1.639 / 23.5 | element 5, asphere |
| 11 | -45.93 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.389 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.42904 | -1.3068E-03 | -6.636E-03 | -1.2245E-02 | 8.8627E-03 | -1.2206E-02 | 0 | 0 |
| 2 | -90 | -1.0025E-01 | 2.1408E-01 | -2.6322E-01 | 1.0487E-01 | 4.5007E-03 | -1.0679E-02 | 0 |
| 4 | 40.245 | -2.7093E-01 | 9.2593E-01 | -1.3061E+00 | 9.7801E-01 | -3.6223E-01 | 4.0832E-02 | 0 |
| 5 | -0.4423 | -2.5761E-01 | 9.7135E-01 | -1.3235E+00 | 1.1637E+00 | -4.623E-01 | 0 | 0 |
| 6 | -90 | -1.0279E-01 | 8.2084E-02 | 2.9196E-01 | -6.3398E-01 | 6.133E-01 | -2.3488E-01 | 0 |
| 7 | -67.374 | -6.6854E-02 | 6.866E-02 | 8.0625E-02 | -1.6149E-01 | 1.5857E-01 | -6.1417E-02 | 0 |
| 8 | -26.545 | -1.5119E-01 | -5.6017E-02 | 5.1859E-02 | -6.5308E-03 | -1.8934E-03 | 1.9689E-03 | -8.3164E-04 |
| 9 | -3.7654 | -1.3432E-01 | 2.2325E-03 | 4.3509E-02 | -3.0644E-02 | 9.9881E-03 | -1.5956E-03 | 9.5511E-05 |
| 10 | -90 | -7.5912E-02 | 9.5163E-02 | -4.956E-02 | 1.3138E-02 | -2.0572E-03 | 2.0457E-04 | -1.0121E-05 |
| 11 | -84 | -9.4207E-02 | 6.841E-02 | -2.2383E-02 | 3.5797E-03 | -2.6916E-04 | 3.5139E-06 | 7.0478E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.0221 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.54 | mm | 0.0443 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 32.58 | mm | 0.261 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.91 | mm | 0.0633 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -45.66 | mm | 0.365 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
