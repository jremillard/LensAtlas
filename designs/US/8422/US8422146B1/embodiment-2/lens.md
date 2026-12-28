# Miniature camera lens, 4 elements, 2.14 mm, f/2.45

- lens: US8422146B1/embodiment-2
- source: US8422146B1
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: 2.45
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Imaging lens assembly". It has
4 elements and 8 aspheric surfaces. The focal length is 2.14 mm at f/2.45, with a half field of 36.9
degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04 | air | stop |
| 2 | 1.15815 | 0.365 | 1.544 / 55.9 | element 1, asphere |
| 3 | 41.1025 | 0.266 | air | asphere |
| 4 | -3.2261 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 5 | 28.9855 | 0.199 | air | asphere |
| 6 | -1.93285 | 0.511 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.46779 | 0.087 | air | asphere |
| 8 | -42.3593 | 0.33 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.57613 | 0.5 | air | asphere |
| 10 | infinity | 0.15 | 1.517 / 64.2 |  |
| 11 | infinity | 0.214 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.525929 | -3.66511E-02 | -7.52672E-01 | 3.72569E+00 | -1.48952E+01 | -2.53139E+00 | -6.93975E-02 | 0 |
| 3 | -29.9491 | -3.3543E-01 | -1.15583E+00 | 1.66508E+00 | -6.18533E+00 | -3.41071E+00 | -7.99059E+00 | 0 |
| 4 | 3 | -5.26234E-01 | -2.0874E+00 | 1.31909E+00 | 8.34227E+00 | -2.35877E+00 | 0 | 0 |
| 5 | -1 | -2.31049E-02 | -6.92096E-01 | -1.24144E+00 | 6.40601E+00 | -3.5506E+00 | 0 | 0 |
| 6 | 1.52997 | 1.58449E-01 | 4.04609E-01 | 1.76597E+00 | -1.35454E+01 | 2.70318E+01 | -1.53108E+01 | -3.84605E+00 |
| 7 | -3.07718 | -6.05718E-01 | 1.19861E+00 | -9.60538E-01 | 9.45543E-01 | 1.5146E+00 | -1.41912E+00 | -9.21911E-01 |
| 8 | -1 | -1.72059E-01 | -4.4043E-02 | 2.89331E-01 | -1.61892E-01 | -2.23819E-03 | 2.38254E-02 | -5.12763E-03 |
| 9 | -6.56964 | -3.11352E-01 | 3.26212E-01 | -3.23137E-01 | 2.20942E-01 | -9.34469E-02 | 2.07722E-02 | -1.64572E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.46 | mm | 0.0357 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.01 | mm | 0.00808 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.04 | mm | 0.00832 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
