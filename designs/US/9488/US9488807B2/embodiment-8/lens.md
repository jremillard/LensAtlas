# Miniature camera lens, 5 elements, 5.52 mm, f/1.6

- lens: US9488807B2/embodiment-8
- source: US9488807B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.52
- f_number: 1.6
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.52 mm at f/1.6, with a half field of 30.2 degrees.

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
- Half field: 30.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.73 | air | stop |
| 2 | 2.377 | 1.473 | 1.53 / 55.8 | element 1, asphere |
| 3 | 4.318 | 0.073 | air | asphere |
| 4 | 2.512 | 0.4 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.536 | 0.725 | air | asphere |
| 6 | 96.458 | 1.673 | 1.541 / 56 | element 3, asphere |
| 7 | -81.015 | 0.167 | air | asphere |
| 8 | 5.149 | 0.867 | 1.566 / 36.8 | element 4, asphere |
| 9 | -2.473 | 0.265 | air | asphere |
| 10 | -4.259 | 0.265 | 1.608 / 27.9 | element 5, asphere |
| 11 | 2.116 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.428 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.1008 | 1.7E-02 | 8.6555E-03 | -1.216E-02 | 9.804E-03 | -4.2791E-03 | 9.7885E-04 | -9.1589E-05 |
| 3 | 2.4614 | -2.1923E-01 | 2.2811E-01 | -1.5328E-01 | 6.3614E-02 | -1.5134E-02 | 1.5882E-03 | -2.1582E-05 |
| 4 | -11.35 | -1.666E-01 | 1.2095E-01 | -1.3759E-02 | -4.3239E-02 | 3.2835E-02 | -1.0083E-02 | 1.1633E-03 |
| 5 | -19.84 | 6.3579E-02 | -1.5519E-01 | 2.3416E-01 | -2.0149E-01 | 1.0152E-01 | -2.7589E-02 | 3.1668E-03 |
| 6 | -90 | -2.2612E-02 | 6.3921E-03 | -1.0998E-02 | 1.1217E-02 | -6.6512E-03 | 2.1339E-03 | -2.5533E-04 |
| 7 | 90 | -7.8315E-02 | 9.1798E-03 | 3.1283E-03 | -1.9429E-03 | 5.5527E-04 | -9.8921E-05 | 1.1447E-05 |
| 8 | -39.089 | -1.5534E-02 | -6.4546E-03 | -1.9506E-03 | 1.6028E-03 | -8.8235E-04 | 2.4871E-04 | -2.3105E-05 |
| 9 | -16.115 | 6.1255E-02 | -7.5242E-03 | -6.3847E-03 | 2.8854E-03 | -5.2722E-04 | 4.6462E-05 | -1.6279E-06 |
| 10 | -82.829 | -3.4972E-02 | 1.9804E-03 | 5.8178E-03 | -1.9736E-03 | 2.8565E-04 | -1.9988E-05 | 5.5228E-07 |
| 11 | -0.54542 | -1.286E-01 | 4.4359E-02 | -1.2954E-02 | 2.4996E-03 | -2.9633E-04 | 1.9651E-05 | -5.6711E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.52 | mm | 0.0221 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.9 | mm | 0.0632 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 56.1 | mm | 0.449 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 81.7 | mm | 0.654 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.08 | mm | 0.0246 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
