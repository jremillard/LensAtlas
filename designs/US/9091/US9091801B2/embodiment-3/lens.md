# Miniature camera lens, 5 elements, 3.88 mm, f/2.5

- lens: US9091801B2/embodiment-3
- source: US9091801B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.5
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.88 mm at f/2.5, with a half field
of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 1.741 | 0.557 | 1.544 / 55.9 | element 1, asphere |
| 3 | -61.335 | 0.116 | air | asphere |
| 4 | -2.466 | 0.31 | 1.634 / 23.8 | element 2, asphere |
| 5 | -2.104 | 0.1 | air | asphere |
| 6 | -18.868 | 0.265 | 1.65 / 21.4 | element 3, asphere |
| 7 | 4.353 | 0.445 | air | asphere |
| 8 | 2.474 | 0.48 | 1.53 / 55.8 | element 4, asphere |
| 9 | 2.772 | 0.597 | air | asphere |
| 10 | 2.195 | 0.7 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.43 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.4453 | 2.6148E-03 | 6.7454E-02 | -4.0649E-01 | 5.9576E-01 | -4.2755E-01 | -2.9605E-02 |
| 3 | -1 | -1.9374E-01 | -1.5519E-01 | 8.6949E-01 | -1.8553E+00 | 1.4329E+00 | -2.668E-01 |
| 4 | 5.6177 | -6.8543E-02 | 2.721E-01 | 2.8104E-01 | -1.4269E+00 | 1.2075E+00 | 0 |
| 5 | 0.75879 | 1.6607E-01 | 1.2012E-01 | -5.2587E-01 | 2.3286E-01 | 6.2874E-02 | 0 |
| 6 | -15 | 1.1211E-01 | -1.1545E-01 | -2.7913E-01 | 2.7945E-01 | -2.1689E-02 | 0 |
| 7 | -15 | -2.8887E-02 | 9.1293E-02 | -1.2598E-01 | -1.4926E-02 | 2.1114E-01 | -1.0165E-01 |
| 8 | -1 | -1.2097E-01 | 8.8751E-02 | -7.939E-02 | 4.132E-02 | -1.9357E-02 | 4.2234E-03 |
| 9 | 1.0705 | -1.6065E-01 | 1.1457E-01 | -5.6335E-02 | 9.9183E-03 | 7.9241E-04 | -3.8292E-04 |
| 10 | -0.44645 | -2.4291E-01 | 2.866E-02 | 1.3594E-02 | -3.1274E-03 | -4.9431E-05 | 2.3963E-05 |
| 11 | -0.83162 | -2.1549E-01 | 7.1212E-02 | -1.9868E-02 | 3.497E-03 | -3.5292E-04 | 1.5457E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.98 | mm | 0.136 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.42 | mm | 0.0434 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 27.87 | mm | 0.223 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.26 | mm | 0.0901 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
