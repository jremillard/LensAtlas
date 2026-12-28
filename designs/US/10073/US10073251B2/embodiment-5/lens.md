# Miniature camera lens, 6 elements, 4 mm, f/2.2

- lens: US10073251B2/embodiment-5
- source: US10073251B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 2.2
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4 mm at f/2.2, with a half field of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.348 | 0.578 | 1.544 / 55.9 | element 1, asphere |
| 2 | -8.932 | 0.034 | air | asphere |
| 3 | -8.795 | 0.2 | 1.66 / 20.4 | element 2, asphere |
| 4 | 32.858 | 0.365 | air | asphere |
| 5 | infinity | 0.425 | air | stop |
| 6 | 2.702 | 0.211 | 1.66 / 20.4 | element 3, asphere |
| 7 | 2.388 | 0.404 | air | asphere |
| 8 | -3.311 | 0.379 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.099 | 0.03 | air | asphere |
| 10 | 1.283 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.38 | 0.881 | air | asphere |
| 12 | -3.965 | 0.35 | 1.515 / 56.5 | element 6, asphere |
| 13 | 4.048 | 0.3 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.233 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.48922 | -2.1023E-02 | 2.3467E-02 | -7.3432E-02 | 8.5449E-02 | -4.9748E-02 | 9.9745E-03 | 0 |
| 2 | 0 | -1.6585E-01 | 4.1162E-01 | -5.0006E-01 | 3.2414E-01 | -1.1115E-01 | 1.5663E-02 | 0 |
| 3 | 0 | -2.1045E-01 | 5.625E-01 | -7.6343E-01 | 5.6619E-01 | -2.166E-01 | 3.4546E-02 | 0 |
| 4 | 0 | -1.0134E-01 | 1.9893E-01 | -3.3478E-01 | 3.1833E-01 | -1.5285E-01 | 3.0052E-02 | 0 |
| 6 | 0 | -1.6112E-01 | -6.6689E-02 | 9.5424E-02 | -2.487E-02 | 1.5044E-02 | -4.5253E-03 | 0 |
| 7 | 0 | -1.1948E-01 | -1.3031E-01 | 1.774E-01 | -1.3006E-01 | 6.6738E-02 | -1.0637E-02 | 0 |
| 8 | -86.612 | 8.8861E-02 | -1.2874E-02 | -2.0338E-02 | 6.4553E-03 | -1.5794E-03 | 0 | 0 |
| 9 | -13.99 | -6.7762E-02 | 6.9245E-02 | 5.5117E-02 | -7.1194E-02 | 2.497E-02 | -3.0087E-03 | 0 |
| 10 | -1 | -2.7696E-01 | 1.6298E-01 | -1.1021E-01 | 4.2739E-02 | -7.8456E-03 | 5.7013E-04 | -5.8819E-06 |
| 11 | -1.0243 | -1.9451E-01 | 8.9315E-02 | -4.6748E-02 | 1.4703E-02 | -1.4563E-03 | -2.0035E-04 | 3.4529E-05 |
| 12 | -3.3931 | -2.8196E-01 | 3.0475E-01 | -2.0642E-01 | 8.7753E-02 | -2.1018E-02 | 2.5604E-03 | -1.2321E-04 |
| 13 | -3.978 | -2.6409E-01 | 2.1247E-01 | -1.1067E-01 | 3.4139E-02 | -6.0504E-03 | 5.6826E-04 | -2.1826E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.49 | mm | 0.0839 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -42.56 | mm | 0.34 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.5 | mm | 0.076 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.08 | mm | 0.129 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.84 | mm | 0.0307 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
