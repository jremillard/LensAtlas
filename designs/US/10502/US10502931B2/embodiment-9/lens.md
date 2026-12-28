# Miniature camera lens, 7 elements, 5.03 mm, f/1.8

- lens: US10502931B2/embodiment-9
- source: US10502931B2
- example: Embodiment 9, TABLE-US-00032 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.03
- f_number: 1.8
- half_field_deg: 29.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image picking-up system,
image capturing apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The
focal length is 5.03 mm at f/1.8, with a half field of 29.8 degrees.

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
- Half field: 29.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.055 | 0.19 | 1.639 / 23.2 | element 1, asphere |
| 2 | 8.763 | 0.1 | air | asphere |
| 3 | 2.623 | 0.356 | 1.544 / 55.9 | element 2, asphere |
| 4 | 2.777 | 0.164 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 1.981 | 0.909 | 1.544 / 55.9 | element 3, asphere |
| 7 | 8.366 | 0.05 | air | asphere |
| 8 | 3.474 | 0.261 | 1.671 / 19.5 | element 4, asphere |
| 9 | 3.071 | 0.808 | air | asphere |
| 10 | 5.386 | 0.225 | 1.511 / 56.8 | element 5, asphere |
| 11 | 3.981 | 0.437 | air | asphere |
| 12 | 6.024 | 1.115 | 1.544 / 55.9 | element 6, asphere |
| 13 | -4.612 | 0.604 | air | asphere |
| 14 | -1.624 | 0.245 | 1.534 / 55.9 | element 7, asphere |
| 15 | -35.714 | 0.4 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.225 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -34.934 | 8.1544E-03 | -1.8116E-02 | 9.8382E-03 | -1.7835E-03 | 9.9399E-05 | 0 | 0 |
| 2 | -42.37 | 2.9446E-02 | -3.138E-02 | 1.3095E-02 | -1.5525E-03 | 0 | 0 | 0 |
| 3 | -0.050519 | -3.2411E-02 | 1.1916E-02 | -9.9394E-03 | 1.4148E-03 | 0 | 0 | 0 |
| 4 | -0.38361 | -1.2015E-01 | 7.0322E-02 | -3.0051E-02 | 4.347E-03 | 0 | 0 | 0 |
| 6 | -3.7586 | -1.2952E-02 | 1.2982E-02 | 2.227E-03 | -2.0795E-03 | 0 | 0 | 0 |
| 7 | -89.603 | -1.5784E-01 | 1.945E-01 | -1.1487E-01 | 3.0343E-02 | -3.1207E-03 | 0 | 0 |
| 8 | -27.279 | -1.2944E-01 | 1.8699E-01 | -1.087E-01 | 2.403E-02 | 1.5088E-04 | -4.1799E-04 | 0 |
| 9 | 2.7373 | -8.2127E-02 | 8.2677E-02 | -4.7292E-02 | 1.1704E-02 | -4.3895E-04 | 0 | 0 |
| 10 | -89.741 | -5.8663E-02 | 1.6093E-02 | 2.2265E-02 | -1.0773E-02 | 1.1272E-03 | 0 | 0 |
| 11 | -18.58 | -1.2105E-01 | 9.1385E-02 | -5.149E-02 | 3.6125E-02 | -1.3288E-02 | 1.702E-03 | 0 |
| 12 | 11.322 | -6.2483E-02 | 2.3129E-02 | -4.2024E-02 | 3.6979E-02 | -1.8384E-02 | 4.8636E-03 | -5.4087E-04 |
| 13 | -5.3713 | -1.9636E-03 | 9.3172E-03 | -3.0281E-02 | 1.7123E-02 | -4.8942E-03 | 7.1616E-04 | -4.0176E-05 |
| 14 | -4.8372 | -1.6754E-02 | 4.1616E-03 | -4.5848E-02 | 3.3391E-02 | -1.0901E-02 | 1.8087E-03 | -1.2242E-04 |
| 15 | -4.6564 | 6.1171E-02 | -6.4107E-02 | 2.6253E-02 | -5.9641E-03 | 7.8766E-04 | -5.6801E-05 | 1.726E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.03 | mm | 0.0201 | printed | TABLE-US-00032 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -28.47 | mm | 0.228 | printed | TABLE-US-00032 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 47.96 | mm | 0.384 | printed | TABLE-US-00032 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.54 | mm | 0.0363 | printed | TABLE-US-00032 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -53.4 | mm | 0.427 | printed | TABLE-US-00032 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -31.58 | mm | 0.253 | printed | TABLE-US-00032 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.98 | mm | 0.0398 | printed | TABLE-US-00032 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.19 | mm | 0.0255 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
