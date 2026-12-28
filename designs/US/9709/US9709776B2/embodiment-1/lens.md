# Miniature camera lens, 6 elements, 6.2 mm, f/2.6

- lens: US9709776B2/embodiment-1
- source: US9709776B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2
- f_number: 2.6
- half_field_deg: 20.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 6.2 mm at f/2.6, with a half field of 20.8 degrees.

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
- Half field: 20.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.556 | air | stop |
| 2 | 1.564 | 0.93 | 1.544 / 56 | element 1, asphere |
| 3 | 31.758 | 0.186 | air | asphere |
| 4 | -44.351 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.205 | 0.527 | air | asphere |
| 6 | 9.663 | 0.338 | 1.544 / 56 | element 3, asphere |
| 7 | 9.65 | 0.331 | air | asphere |
| 8 | -18.268 | 0.396 | 1.639 / 23.5 | element 4, asphere |
| 9 | -10.977 | 0.876 | air | asphere |
| 10 | -10.622 | 0.331 | 1.544 / 56 | element 5, asphere |
| 11 | 3.341 | 0.127 | air | asphere |
| 12 | 22.127 | 0.884 | 1.639 / 23.5 | element 6, asphere |
| 13 | -20.47 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.216 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.10422 | 5.9279E-03 | -3.8975E-03 | 1.4508E-02 | -1.1007E-02 | 5.2654E-03 | 0 | 0 |
| 3 | 63.26 | -2.7661E-02 | -9.6731E-03 | 2.0694E-01 | -3.3157E-01 | 2.3573E-01 | -6.7427E-02 | 0 |
| 4 | -73.778 | -1.0725E-01 | 1.9351E-01 | 1.2238E-01 | -5.4985E-01 | 4.9928E-01 | -1.6523E-01 | 0 |
| 5 | -1.1468 | -4.4849E-02 | 2.7318E-01 | -7.4407E-02 | -1.2947E-01 | 9.0637E-02 | 0 | 0 |
| 6 | 33.839 | -7.8106E-03 | 6.473E-02 | 1.29E-01 | -2.3188E-01 | 1.5174E-01 | -4.1142E-02 | 0 |
| 7 | 63.338 | 3.8423E-03 | 6.0197E-02 | 6.8136E-02 | -1.1957E-01 | 8.6201E-02 | -3.0009E-02 | 0 |
| 8 | 39.095 | -1.2216E-02 | 4.2458E-03 | 9.3324E-05 | 1.3554E-04 | 0 | 0 | 0 |
| 9 | 34.521 | -2.6235E-03 | -1.0102E-03 | 5.0678E-04 | -2.2581E-06 | 0 | 0 | 0 |
| 10 | 37.259 | -1.365E-01 | -3.1139E-02 | 8.0188E-02 | -3.5736E-02 | 3.1094E-03 | 1.658E-03 | -3.1116E-04 |
| 11 | 0.1117 | -1.792E-01 | 4.1315E-02 | 3.1426E-02 | -2.7518E-02 | 8.8466E-03 | -1.377E-03 | 8.6696E-05 |
| 12 | -90 | -8.3888E-02 | 9.4433E-02 | -4.84E-02 | 1.3883E-02 | -2.3698E-03 | 2.2308E-04 | -8.8134E-06 |
| 13 | 73.132 | -8.3507E-02 | 7.6778E-02 | -3.3033E-02 | 8.0335E-03 | -1.1644E-03 | 9.3121E-05 | -3.0641E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.67 | mm | 0.0374 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1607.98 | mm | 12.9 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 42.17 | mm | 0.337 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.63 | mm | 0.037 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 16.79 | mm | 0.134 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
