# Miniature camera lens, 6 elements, 3.14 mm, f/2.4

- lens: US8743483B2/embodiment-3
- source: US8743483B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.14
- f_number: 2.4
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.14 mm at f/2.4, with a half field of
41.2 degrees.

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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.074 | air | stop |
| 2 | 1.562 | 0.2 | 1.634 / 23.8 | element 1, asphere |
| 3 | 1.298 | 0.088 | air | asphere |
| 4 | 1.77 | 0.566 | 1.544 / 55.9 | element 2, asphere |
| 5 | -6.269 | 0.487 | air | asphere |
| 6 | -2.213 | 0.303 | 1.65 / 21.4 | element 3, asphere |
| 7 | -5.184 | 0.118 | air | asphere |
| 8 | 1.932 | 0.332 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.572 | 0.227 | air | asphere |
| 10 | -34.287 | 0.463 | 1.535 / 56.3 | element 5, asphere |
| 11 | -1.628 | 0.202 | air | asphere |
| 12 | 2.29 | 0.424 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.804 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.165 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.0475 | -5.9921E-02 | -3.6047E-02 | -1.191E-02 | -1.1242E-01 | 1.1213E-01 | 1.87E-02 | 0 |
| 3 | -0.73825 | -1.6109E-01 | -4.4051E-02 | 6.5536E-02 | -2.4132E-01 | 2.8414E-01 | -1.1039E-01 | 0 |
| 4 | -1.2964 | -1.3602E-02 | -1.2858E-02 | -2.7485E-02 | 2.4823E-02 | -1.2108E-02 | 0 | 0 |
| 5 | 9.9629 | -7.5637E-02 | -4.6253E-03 | -7.9482E-02 | 1.2865E-01 | -6.5186E-02 | 0 | 0 |
| 6 | 2.8707 | -5.9103E-02 | -1.847E-02 | -1.536E-01 | 6.4669E-01 | -5.3786E-01 | 1.4863E-01 | 0 |
| 7 | -20 | -7.7824E-02 | -1.5808E-01 | 2.4902E-01 | -7.2128E-02 | 1.2385E-02 | -7.3239E-03 | 0 |
| 8 | -0.85297 | -3.0545E-02 | -1.6486E-01 | 1.2443E-01 | -1.6402E-02 | -1.7065E-02 | 5.0503E-03 | 0 |
| 9 | -7.966 | 1.7727E-01 | -3.5411E-01 | 1.8471E-01 | 3.9442E-03 | -4.0608E-02 | 1.4395E-02 | -1.5434E-03 |
| 10 | -4.8721 | 3.5949E-01 | -3.5004E-01 | 1.3009E-01 | -1.4227E-02 | -7.2892E-03 | 2.8577E-03 | -2.8268E-04 |
| 11 | -2.6694 | 4.363E-01 | -2.7586E-01 | 7.8508E-02 | -8.0705E-03 | -1.0484E-03 | 3.0977E-04 | -1.8454E-05 |
| 12 | -3.3672 | -2.1345E-01 | 5.5319E-02 | 1.922E-02 | -1.4674E-02 | 3.4448E-03 | -3.529E-04 | 1.2879E-05 |
| 13 | -3.5711 | -1.5581E-01 | 9.5017E-02 | -4.0468E-02 | 1.0954E-02 | -1.8419E-03 | 1.7465E-04 | -7.0263E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.14 | mm | 0.0126 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.22 | mm | 0.138 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.19 | mm | 0.0495 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.06 | mm | 0.0965 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.53 | mm | 0.0202 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
