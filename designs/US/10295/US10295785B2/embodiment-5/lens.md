# Miniature camera lens, 7 elements, 8.007 mm, f/1.4

- lens: US10295785B2/embodiment-5
- source: US10295785B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.007
- f_number: 1.4
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 8.007 mm at
f/1.4, with a half field of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.58335 | air | stop |
| 2 | 6.64662 | 0.397928 | 1.565 / 58 | element 1, asphere |
| 3 | 5.25623 | 0.283744 | air | asphere |
| 4 | 3.71325 | 0.742511 | 1.565 / 58 | element 2, asphere |
| 5 | 6.74513 | 1.074147 | air | asphere |
| 6 | 5.48461 | 0.2918 | 1.661 / 20.4 | element 3, asphere |
| 7 | 4.31612 | 0.47071 | air | asphere |
| 8 | -238.046 | 2.505431 | 1.565 / 58 | element 4, asphere |
| 9 | -3.86946 | 0.625032 | air | asphere |
| 10 | -8.93864 | 0.725621 | 1.544 / 55.9 | element 5, asphere |
| 11 | 11.92597 | 0.904884 | air | asphere |
| 12 | 10.04936 | 1.883706 | 1.583 / 30.2 | element 6, asphere |
| 13 | -2.2618 | 0.05 | air | asphere |
| 14 | 13.27387 | 0.994877 | 1.661 / 20.4 | element 7, asphere |
| 15 | 1.68238 | 1.5 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.81835 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.74631E-03 | 7.02748E-04 | -6.43396E-05 | 2.48174E-06 |
| 3 | 0 | -1.45902E-02 | 1.86591E-03 | -1.67177E-04 | 6.44064E-06 |
| 4 | 0 | -1.01631E-02 | 3.97548E-04 | -8.47892E-05 | 2.77471E-06 |
| 5 | 0 | 3.66341E-04 | -7.22942E-04 | 7.2316E-06 | -3.93349E-07 |
| 6 | 0 | -1.83195E-02 | 3.83296E-04 | -4.20008E-05 | 1.0906E-06 |
| 7 | 0 | -1.75693E-02 | 6.98827E-04 | -2.88985E-05 | 3.73437E-08 |
| 8 | 50 | -2.04184E-03 | 1.71598E-04 | -3.00524E-05 | 5.17134E-07 |
| 9 | -3.743928 | -5.11732E-03 | 1.38903E-04 | -6.7702E-06 | 1.88537E-07 |
| 10 | 1.401527 | -2.4736E-03 | 3.67677E-04 | -1.21472E-05 | 1.5133E-07 |
| 11 | -50 | -6.90957E-03 | 2.12756E-04 | -2.71239E-06 | 1.20898E-08 |
| 12 | -10.534321 | 8.77768E-04 | -1.23371E-04 | 3.43978E-06 | -1.43643E-07 |
| 13 | -7.862478 | 2.88402E-03 | -7.06382E-05 | -1.90258E-06 | 3.80495E-08 |
| 14 | -29.148772 | -4.86974E-03 | 2.04653E-05 | 5.76532E-06 | -1.26461E-07 |
| 15 | -5.102393 | -2.53131E-03 | 7.72532E-05 | -1.42055E-06 | 8.91223E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.0065 | mm | 0.032 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -49.4526 | mm | 0.396 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 13.3891 | mm | 0.107 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -33.7541 | mm | 0.27 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.91314 | mm | 0.0553 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.24782 | mm | 0.074 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.33676 | mm | 0.0267 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.99198 | mm | 0.0239 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated -34.0307), `f_element7` (calculated -3.01768): patent
  computes focal lengths at 555 nm; the table's indices are d-line (about 1% for high-dispersion
  elements).
