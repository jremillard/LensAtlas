# Miniature camera lens, 5 elements, 9.15 mm, f/2.8

- lens: US10175458B2/embodiment-2
- source: US10175458B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.15
- f_number: 2.8
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9.15 mm at f/2.8, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5 | 1.559 / 40.4 |  |
| 2 | infinity | 0.2 | air |  |
| 3 | 2.47 | 1.375 | 1.545 / 56 | element 1, asphere |
| 4 | -16.381 | 0.096 | air | asphere |
| 5 | infinity | 0.122 | air | stop |
| 6 | -3.784 | 0.35 | 1.639 / 23.3 | element 2, asphere |
| 7 | 5.31 | 0.045 | air | asphere |
| 8 | 1.987 | 0.51 | 1.66 / 20.4 | element 3, asphere |
| 9 | 3.329 | 0.164 | air | asphere |
| 10 | 169.384 | 0.5 | 1.671 / 19.5 | element 4, asphere |
| 11 | -6409.622 | 0.24 | air | asphere |
| 12 | 9.972 | 0.5 | 1.584 / 28.2 | element 5, asphere |
| 13 | 3.901 | 0.4 | air | asphere |
| 14 | infinity | 5 | 1.559 / 40.4 |  |
| 15 | infinity | 0.35 | air |  |
| 16 | infinity | 0.11 | 1.517 / 64.2 |  |
| 17 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0.23007 | -6.3911E-03 | 6.1418E-03 | -4.8805E-03 | 1.6399E-03 | -2.2872E-04 | 0 |
| 4 | -12.832 | 2.9921E-02 | 5.5882E-02 | -1.0639E-01 | 7.4521E-02 | -2.4436E-02 | 3.0842E-03 |
| 6 | -1.8587 | 2.1187E-01 | -1.5308E-01 | 3.4717E-02 | 1.9417E-02 | -1.3341E-02 | 2.2774E-03 |
| 7 | -0.49766 | 8.1243E-02 | -9.735E-02 | 2.2222E-02 | 9.9607E-03 | -3.7761E-03 | 6.1958E-04 |
| 8 | -0.67275 | -1.3478E-01 | 5.0827E-02 | 1.7035E-03 | -3.2226E-02 | 2.6761E-02 | -5.766E-03 |
| 9 | 4.8902 | -2.7609E-02 | -3.1918E-02 | 1.2981E-01 | -1.5861E-01 | 8.5551E-02 | -1.6072E-02 |
| 10 | -90 | 1.3054E-01 | -5.016E-02 | 6.8676E-02 | -1.0117E-01 | 6.181E-02 | -1.3613E-02 |
| 11 | -90 | 1.1649E-01 | 4.2535E-02 | -1.2998E-01 | 1.09E-01 | -4.4954E-02 | 6.8919E-03 |
| 12 | -16.271 | -4.8428E-02 | 8.5686E-02 | -1.5516E-01 | 1.3863E-01 | -5.9815E-02 | 1.026E-02 |
| 13 | -19.802 | -3.2406E-02 | 2.7881E-02 | -4.7107E-02 | 3.9528E-02 | -1.6127E-02 | 2.5976E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.15 | mm | 0.0366 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.04 | mm | 0.0323 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.41 | mm | 0.0273 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.49 | mm | 0.0519 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 246.02 | mm | 1.97 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.31 | mm | 0.0905 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
