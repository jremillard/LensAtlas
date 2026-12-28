# Miniature camera lens, 5 elements, 2.75 mm, f/1.8

- lens: US8717687B2/embodiment-9
- source: US8717687B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.75
- f_number: 1.8
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.75 mm at f/1.8, with a half field of 35.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.33793 | 0.648 | 1.544 / 55.9 | element 1, asphere |
| 2 | -8.4781 | 0.04 | air | asphere |
| 3 | infinity | 0.008 | air | stop |
| 4 | -89.2857 | 0.22 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.0068 | 0.352 | air | asphere |
| 6 | -14.7572 | 0.262 | 1.65 / 21.4 | element 3, asphere |
| 7 | -23.5849 | 0.08 | air | asphere |
| 8 | -1.94367 | 0.723 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.90043 | 0.05 | air | asphere |
| 10 | 4.4395 | 0.78 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.01701 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.163 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.66707 | 4.32613E-01 | -6.31533E-01 | 8.2133E-01 | -5.21774E-01 | -1.28512E-01 | 1.81984E-01 | 0 |
| 2 | 11.5815 | 1.30961E-01 | -9.34124E-02 | -7.89523E-01 | 2.22488E+00 | -2.41966E+00 | 1.0127E+00 | 0 |
| 4 | -1 | 1.69085E-01 | -2.06156E-01 | 3.12027E-01 | -1.57849E+00 | 5.18913E+00 | -4.51671E+00 | 0 |
| 5 | -36.5037 | 2.06113E-01 | -4.27217E-01 | 1.13699E+00 | -2.35019E+00 | 2.95508E+00 | -1.14527E+00 | 0 |
| 6 | -1 | -5.05007E-01 | 5.37283E-01 | -4.77152E+00 | 1.01887E+01 | -1.10728E+01 | 1.60455E-07 | 4.0088E+00 |
| 7 | -1 | -2.69257E-01 | 8.39095E-01 | -3.47625E+00 | 7.56118E+00 | -9.89441E+00 | 7.03783E+00 | -2.02948E+00 |
| 8 | -20.4866 | -2.10799E-01 | 8.63108E-01 | -1.4478E+00 | 1.1602E+00 | -3.88497E-01 | 3.04449E-02 | 0 |
| 9 | -2.40466 | -3.39697E-01 | 4.07258E-01 | -5.38344E-01 | 4.54351E-01 | -1.67212E-01 | 3.27626E-02 | 0 |
| 10 | -90 | -2.82656E-01 | 1.77008E-01 | -2.45778E-02 | -3.95399E-02 | 2.43008E-02 | -4.03954E-03 | 0 |
| 11 | -4.20854 | -1.71092E-01 | 1.39035E-01 | -8.14918E-02 | 2.85695E-02 | -5.59847E-03 | 4.58135E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.75 | mm | 0.011 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.17 | mm | 0.0174 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.47 | mm | 0.0358 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -61.4 | mm | 0.491 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.68 | mm | 0.0214 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
