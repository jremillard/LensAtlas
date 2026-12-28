# Miniature camera lens, 6 elements, 4.17 mm, f/2.3

- lens: US9279960B2/embodiment-8
- source: US9279960B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 2.3
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile terminal". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.17 mm at f/2.3, with a half field of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.267 | air | stop |
| 2 | 1.712 | 0.496 | 1.544 / 55.9 | element 1, asphere |
| 3 | -246.053 | 0.068 | air | asphere |
| 4 | 2.903 | 0.204 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.616 | 0.699 | air | asphere |
| 6 | 5.944 | 0.24 | 1.65 / 21.4 | element 3, asphere |
| 7 | 4.512 | 0.192 | air | asphere |
| 8 | -24.923 | 0.709 | 1.544 / 55.9 | element 4, asphere |
| 9 | 61.157 | 0.05 | air | asphere |
| 10 | 8.388 | 0.653 | 1.544 / 55.9 | element 5, asphere |
| 11 | -75.485 | 0.05 | air | asphere |
| 12 | 1.549 | 0.8 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.35 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.292 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.2503 | -2.1281E-02 | -1.0878E-02 | -1.1853E-02 | 3.4426E-03 | 6.2896E-04 | -8.3279E-03 | 0 |
| 3 | -1 | 4.1822E-02 | -1.2965E-02 | 1.1195E-02 | 7.0524E-03 | -3.0961E-02 | 2.1335E-02 | 0 |
| 4 | -1 | -6.8932E-02 | 7.8671E-02 | -5.2568E-03 | -1.3399E-01 | 1.5318E-01 | -5.9873E-02 | 0 |
| 5 | -5.0251 | 3.1371E-02 | 5.048E-02 | -2.6538E-02 | 7.0257E-03 | -1.0637E-02 | 1.6153E-02 | 0 |
| 6 | 3 | -8.2476E-02 | -8.4993E-02 | 2.0326E-01 | -2.6185E-01 | 1.686E-01 | -3.6456E-02 | -2.7439E-03 |
| 7 | 0.36041 | -8.3135E-02 | -8.2339E-02 | 1.9641E-01 | -2.179E-01 | 1.3022E-01 | -3.4861E-02 | 2.8853E-03 |
| 8 | 3 | -7.1427E-02 | 5.9617E-02 | -1.8152E-02 | 3.5383E-03 | -4.0028E-04 | -4.6094E-06 | 0 |
| 9 | 3 | -1.4172E-01 | 9.9061E-02 | -8.2257E-02 | 5.592E-02 | -2.0092E-02 | 3.4864E-03 | -2.3463E-04 |
| 10 | -20 | 1.0431E-01 | -1.2143E-01 | 6.2994E-02 | -2.3861E-02 | 5.3731E-03 | -4.9317E-04 | 0 |
| 11 | 3 | 1.207E-01 | -7.3599E-02 | 1.7777E-02 | -2.2038E-03 | 1.2897E-04 | -5.637E-06 | 3.6916E-07 |
| 12 | -2.8971 | -1.0092E-01 | 7.103E-04 | 1.2384E-02 | -3.8178E-03 | 5.1838E-04 | -3.3852E-05 | 8.5773E-07 |
| 13 | -1.0146 | -1.715E-01 | 5.8674E-02 | -1.8256E-02 | 4.0365E-03 | -5.2936E-04 | 3.6512E-05 | -1.0219E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.99 | mm | 0.0479 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -30.85 | mm | 0.247 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -32.45 | mm | 0.26 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 13.91 | mm | 0.111 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 46.73 | mm | 0.374 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
