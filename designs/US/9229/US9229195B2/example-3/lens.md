# Miniature camera lens, 5 elements, 2.86 mm, f/2.42

- lens: US9229195B2/example-3
- source: US9229195B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.42
- half_field_deg: 44.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.86 mm at f/2.42, with a half field of 44.8 degrees.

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
- Half field: 44.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air | stop |
| 2 | 5.399 | 0.744 | 1.544 / 55.57 | element 1, asphere |
| 3 | -1.267 | 0.025 | air | asphere |
| 4 | 7.953 | 0.28 | 1.635 / 23.91 | element 2, asphere |
| 5 | 1.683 | 0.558 | air | asphere |
| 6 | -1.458 | 0.632 | 1.544 / 55.57 | element 3, asphere |
| 7 | -0.882 | 0.025 | air | asphere |
| 8 | 3.054 | 0.341 | 1.535 / 56.16 | element 4, asphere |
| 9 | 3.775 | 0.069 | air | asphere |
| 10 | 6.919 | 0.41 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.258 | 0.337 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.624 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -6.215E-02 | -6.172E-01 | 1.641E+00 | -2.092E+00 | 0 | 0 | 0 |
| 3 | -10.7 | -4.916E-01 | 7.376E-01 | -1.37E+00 | 1.833E+00 | -1.176E+00 | 0 | 0 |
| 4 | 0 | -1.099E-01 | -5.274E-02 | 3.689E-01 | -2.903E-01 | 4.039E-02 | 0 | 0 |
| 5 | -9.522 | 1.952E-03 | 5.299E-02 | -1.08E-01 | 1.174E-01 | -5.078E-02 | -5.748E-03 | 0 |
| 6 | 0.251 | 1.112E-01 | -1.049E-01 | 4.323E-01 | -1.902E-01 | -2.099E-01 | 2.245E-01 | -6.215E-02 |
| 7 | -4.61 | -5.935E-01 | 9.766E-01 | -1.271E+00 | 1.187E+00 | -5.594E-01 | 1.025E-01 | 0 |
| 8 | -2.897 | -2.541E-01 | 1.348E-01 | -3.032E-02 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.343E-01 | 5.055E-02 | -8.192E-03 | 0 | 0 | 0 | 0 |
| 10 | 0 | -4.736E-02 | 3.213E-03 | 1.583E-05 | 0 | 0 | 0 | 0 |
| 11 | -4.647 | -1.177E-01 | 7.866E-02 | -4.571E-02 | 1.788E-02 | -4.397E-03 | 5.89E-04 | -3.225E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.8 deg | 2.85 | mm | 0.057 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
