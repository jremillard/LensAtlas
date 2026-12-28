# Miniature camera lens, 5 elements, 3.8 mm, f/2.25

- lens: US9195031B2/example-3
- source: US9195031B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 2.25
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 3.8 mm at f/2.25, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.235 | air | stop |
| 2 | 1.415 | 0.651 | 1.544 / 55.57 | element 1, asphere |
| 3 | -17.597 | 0.039 | air | asphere |
| 4 | -77.642 | 0.2 | 1.635 / 23.97 | element 2, asphere |
| 5 | 2.684 | 0.477 | air | asphere |
| 6 | 45.56 | 0.229 | 1.635 / 23.97 | element 3, asphere |
| 7 | 17.406 | 0.306 | air | asphere |
| 8 | -2.707 | 0.667 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.856 | 0.336 | air | asphere |
| 10 | -6.585 | 0.26 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.26 | 0.26 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.813 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.692 | 2.441E-01 | -1.796E-01 | 1.266E-01 | -2.4E-03 | -6.365E-02 | -1.738E-02 |
| 3 | 0 | 2.794E-02 | 1.067E-02 | -2.808E-01 | 3.587E-01 | -3.105E-01 | 1.012E-01 |
| 4 | 0 | 4.981E-02 | -1.114E-02 | 1.041E-01 | -6.256E-01 | 8.081E-01 | -3.081E-01 |
| 5 | 5.541 | 1.632E-03 | 8.473E-02 | -4.056E-03 | -2.373E-01 | 3.053E-01 | -3.097E-02 |
| 6 | 0 | -2.213E-01 | -1.538E-01 | 2.846E-01 | -1.661E-01 | 1.128E-02 | 0 |
| 7 | -33.89 | -1.947E-01 | -7.219E-02 | 1.175E-01 | -3.009E-02 | 1.255E-02 | 0 |
| 8 | 1.749 | -4.057E-02 | 8.072E-02 | -1.592E-01 | 1.98E-01 | -9.759E-02 | 1.639E-02 |
| 9 | -3.338 | -1.444E-01 | 1.395E-01 | -8.415E-02 | 4.177E-02 | -1.02E-02 | 5.131E-04 |
| 10 | 0 | -3.639E-03 | -2.071E-02 | 8.567E-03 | -6.468E-04 | -1.254E-04 | 1.597E-05 |
| 11 | -9.975 | -6.512E-02 | 1.644E-02 | -4.967E-03 | 1.003E-03 | -1.212E-04 | 6.876E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.22 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.3 deg | 2.93 | mm | 0.0586 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
