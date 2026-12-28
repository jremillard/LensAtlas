# Miniature camera lens, 6 elements, 3.57 mm, f/2

- lens: US10241305B2/embodiment-2
- source: US10241305B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.57
- f_number: 2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.57 mm at f/2, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.295 | air | stop |
| 2 | 1.53 | 0.473 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.645 | 0.174 | air | asphere |
| 4 | 2.527 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.946 | 0.222 | air | asphere |
| 6 | infinity | 0.049 | air |  |
| 7 | 8.073 | 0.599 | 1.544 / 55.9 | element 3, asphere |
| 8 | -2.081 | 0.081 | air | asphere |
| 9 | -1.615 | 0.28 | 1.671 / 19.3 | element 4, asphere |
| 10 | -5.614 | 0.237 | air | asphere |
| 11 | 5.097 | 0.582 | 1.671 / 19.3 | element 5, asphere |
| 12 | -2.069 | 0.182 | air | asphere |
| 13 | -41.579 | 0.39 | 1.639 / 23.5 | element 6, asphere |
| 14 | 1.201 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.352 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.81343 | -2.6567E-02 | -6.5051E-03 | 6.1085E-04 | -2.4073E-02 | 2.0996E-02 | -6.8207E-03 | 0 |
| 3 | -17.102 | -7.9941E-02 | 1.0733E-01 | -9.4517E-02 | 7.31E-02 | -2.8356E-02 | 1.4325E-02 | 0 |
| 4 | -40.952 | -4.6122E-02 | -4.781E-01 | 1.3263E+00 | -1.6096E+00 | 9.8794E-01 | -2.5707E-01 | 0 |
| 5 | -16.551 | 1.3618E-02 | -3.1556E-01 | 9.2293E-01 | -1.0129E+00 | 5.6721E-01 | -1.1929E-01 | 0 |
| 7 | 9.086 | -4.6806E-02 | -4.9427E-02 | -7.8684E-02 | 2.2727E-01 | -2.2649E-01 | 9.4615E-02 | 0 |
| 8 | -1.1824 | 2.1261E-01 | -8.2289E-01 | 1.2845E+00 | -9.7727E-01 | 3.1434E-01 | -2.7514E-02 | 0 |
| 9 | -1.2211 | 2.1248E-01 | -7.9203E-01 | 1.4419E+00 | -1.0643E+00 | 2.0574E-01 | 1.2284E-01 | -5.1565E-02 |
| 10 | 7.1649 | -8.2776E-02 | -2.4555E-01 | 6.8582E-01 | -7.4357E-01 | 4.5664E-01 | -1.503E-01 | 2.0113E-02 |
| 11 | -1.7085 | -1.8818E-02 | -1.7507E-01 | 5.2411E-02 | 8.3845E-02 | -8.4125E-02 | 2.77E-02 | -2.8604E-03 |
| 12 | -19.292 | 6.6513E-02 | -1.9478E-01 | 1.2264E-02 | 1.0633E-01 | -6.5224E-02 | 1.554E-02 | -1.3611E-03 |
| 13 | -1 | -2.5665E-01 | -7.1654E-02 | 1.3759E-01 | -3.9309E-02 | -1.568E-03 | 2.194E-03 | -2.5254E-04 |
| 14 | -7.1753 | -2.0165E-01 | 1.2849E-01 | -5.3004E-02 | 1.3833E-02 | -2.2381E-03 | 2.0044E-04 | -7.3533E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.56 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.11 | mm | 0.0249 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.48 | mm | 0.0278 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.27 | mm | 0.0182 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.82 | mm | 0.0146 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
