# Miniature camera lens, 4 elements, 4.24 mm, f/2.3

- lens: US8503112B2/embodiment-7
- source: US8503112B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.3
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 4.24 mm at f/2.3, with a
half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04 | air | stop |
| 2 | 3.715 | 0.615 | 1.514 / 56.8 | element 1, asphere |
| 3 | -52.4184 | 0.808 | air | asphere |
| 4 | 33.8966 | 0.336 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.0176 | 0.151 | air | asphere |
| 6 | -28.4007 | 2.6 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.2492 | 0.07 | air | asphere |
| 8 | 1.95797 | 0.69 | 1.614 / 25.6 | element 4, asphere |
| 9 | 0.88224 | 1.3 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.33888 | -4.60108E-03 | -1.56613E-03 | -6.11729E-03 | -9.6287E-04 | -5.4389E-04 | 0 | 0 |
| 3 | -43 | -2.31755E-02 | -2.05733E-02 | 1.23818E-02 | -1.10719E-02 | 3.6676E-04 | 0 | 0 |
| 4 | 43 | -1.31508E-01 | 3.72994E-02 | -3.86777E-02 | 1.16254E-02 | -3.48922E-03 | 0 | 0 |
| 5 | -11.4217 | -6.3507E-02 | 1.63695E-02 | -5.15893E-03 | 5.78069E-04 | 4.07447E-05 | 0 | 0 |
| 6 | 43 | 2.87536E-02 | -4.2455E-02 | 3.23839E-02 | -1.51634E-02 | 4.24837E-03 | -6.42867E-04 | 4.0568E-05 |
| 7 | -2.71895 | -3.06902E-02 | 1.65467E-03 | 1.20222E-05 | -1.02275E-04 | 1.7778E-05 | 1.78212E-07 | 0 |
| 8 | -6.06407 | -1.41152E-02 | -1.7243E-03 | 6.3071E-04 | -2.21722E-05 | -1.1403E-05 | 1.46607E-06 | -5.33576E-08 |
| 9 | -3.00705 | -2.04083E-02 | 1.7211E-03 | 2.2272E-04 | -9.80496E-05 | 1.37185E-05 | -9.48673E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.78 | mm | 0.0542 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.22 | mm | 0.0578 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.37 | mm | 0.019 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.46 | mm | 0.0277 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
