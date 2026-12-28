# Miniature camera lens, 5 elements, 5.53 mm, f/3.3

- lens: US9864171B2/embodiment-2
- source: US9864171B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.53
- f_number: 3.3
- half_field_deg: 23.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.53 mm at f/3.3, with a half field of 23.5 degrees.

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
| 1 | 1.561 | 0.531 | 1.544 / 55.9 | element 1, asphere |
| 2 | 69.591 | 0.05 | air | asphere |
| 3 | infinity | 0.146 | air | stop |
| 4 | 8.128 | 0.206 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.325 | 0.389 | air | asphere |
| 6 | 6.618 | 0.474 | 1.639 / 23.5 | element 3, asphere |
| 7 | 13.674 | 1.008 | air | asphere |
| 8 | -136.463 | 0.593 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.896 | 0.117 | air | asphere |
| 10 | 57.587 | 0.622 | 1.639 / 23.5 | element 5, asphere |
| 11 | -56.425 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.668 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.49398 | -2.6303E-03 | -1.7802E-02 | 9.7941E-03 | -1.8875E-02 | -1.2358E-02 | 0 | 0 |
| 2 | 90 | -1.0557E-01 | 1.9345E-01 | -2.2266E-01 | 8.1647E-02 | 4.5007E-03 | -1.0679E-02 | 0 |
| 4 | 65.393 | -2.7564E-01 | 9.2805E-01 | -1.3296E+00 | 1.0055E+00 | -3.6223E-01 | 4.0832E-02 | 0 |
| 5 | 0.95932 | -2.4168E-01 | 9.7502E-01 | -1.3454E+00 | 1.1442E+00 | -4.623E-01 | 0 | 0 |
| 6 | 2.5848 | -8.3802E-02 | 1.2419E-01 | 2.9415E-01 | -6.6205E-01 | 6.133E-01 | -2.3488E-01 | 0 |
| 7 | 60.412 | -5.5054E-02 | 9.332E-02 | 7.4376E-02 | -1.1654E-01 | 1.302E-01 | -6.1417E-02 | 0 |
| 8 | 66 | -1.7327E-01 | -5.5449E-02 | 5.8254E-02 | -6.727E-03 | -3.2069E-03 | 1.4856E-03 | -4.8445E-04 |
| 9 | -0.56778 | -1.387E-01 | -3.6646E-03 | 4.3205E-02 | -3.0613E-02 | 1.0033E-02 | -1.5869E-03 | 8.6121E-05 |
| 10 | -51.597 | -1.0051E-01 | 9.4299E-02 | -4.9552E-02 | 1.293E-02 | -2.149E-03 | 1.8903E-04 | -3.5721E-06 |
| 11 | -84 | -9.7896E-02 | 6.5946E-02 | -2.2866E-02 | 3.5716E-03 | -2.5939E-04 | 5.5024E-06 | 3.2667E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.53 | mm | 0.0221 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.08 | mm | 0.0406 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.56 | mm | 0.156 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 44.7 | mm | 0.358 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
