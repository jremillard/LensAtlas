# Miniature camera lens, 6 elements, 4.02 mm, f/1.68

- lens: US10156702B2/embodiment-3
- source: US10156702B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.02
- f_number: 1.68
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
4.02 mm at f/1.68, with a half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.58 | air | stop |
| 2 | 1.542 | 0.665 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.631 | 0.132 | air | asphere |
| 4 | 2.991 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.148 | 0.361 | air | asphere |
| 6 | infinity | -0.046 | air |  |
| 7 | 4.612 | 0.419 | 1.544 / 55.9 | element 3, asphere |
| 8 | 22.996 | 0.48 | air | asphere |
| 9 | -13.211 | 0.3 | 1.66 / 20.4 | element 4, asphere |
| 10 | 6.584 | 0.113 | air | asphere |
| 11 | 1.598 | 0.377 | 1.66 / 20.4 | element 5, asphere |
| 12 | 5.124 | 0.406 | air | asphere |
| 13 | -11.749 | 0.351 | 1.639 / 23.5 | element 6, asphere |
| 14 | 2.724 | 0.4 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.246 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.23988 | -9.6663E-03 | -8.5752E-03 | 2.0593E-02 | -2.916E-02 | 1.6102E-02 | -2.7991E-03 | 0 |
| 3 | -40.93 | -2.3974E-02 | -2.8101E-03 | 1.1219E-01 | -1.7879E-01 | 1.3686E-01 | -4.1369E-02 | 0 |
| 4 | -20.301 | -1.8173E-01 | 1.7703E-01 | 1.0075E-01 | -3.0169E-01 | 2.4022E-01 | -7.4969E-02 | 0 |
| 5 | -1.3195 | -1.7315E-01 | 2.1024E-01 | 1.251E-01 | -3.6652E-01 | 3.2194E-01 | -1.0069E-01 | 0 |
| 7 | -25.213 | -2.6954E-02 | -2.3443E-02 | 5.3246E-02 | -7.4006E-02 | 6.1226E-02 | -1.5944E-02 | 0 |
| 8 | 41.433 | -4.5946E-02 | 3.3645E-02 | -1.7812E-01 | 2.8819E-01 | -2.632E-01 | 1.2124E-01 | -1.9777E-02 |
| 9 | 61.229 | -6.6272E-02 | 5.8898E-02 | 1.0866E-02 | -2.29E-01 | 2.9413E-01 | -1.6198E-01 | 3.3102E-02 |
| 10 | -7.221 | -3.7755E-01 | 3.4452E-01 | -2.3962E-01 | 9.6427E-02 | -1.4462E-02 | -1.6999E-03 | 5.3708E-04 |
| 11 | -6.0032 | -5.8112E-02 | -1.4499E-01 | -3.6988E-03 | 1.2861E-01 | -9.1209E-02 | 2.5366E-02 | -2.5309E-03 |
| 12 | -74.142 | 1.9578E-01 | -4.8941E-01 | 3.7281E-01 | -1.4638E-01 | 3.0832E-02 | -3.2391E-03 | 1.3076E-04 |
| 13 | 19.209 | -3.5162E-01 | 2.053E-01 | -5.1698E-02 | 5.9119E-03 | -9.1996E-05 | -3.9521E-05 | 2.5565E-06 |
| 14 | -1.3848 | -3.432E-01 | 2.3404E-01 | -9.5303E-02 | 2.315E-02 | -3.2854E-03 | 2.5079E-04 | -7.9366E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.02 | mm | 0.0161 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.43 | mm | 0.0354 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.96 | mm | 0.104 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.53 | mm | 0.0842 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.62 | mm | 0.053 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.43 | mm | 0.0274 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
