# Miniature camera lens, 5 elements, 3.75 mm, f/2.08

- lens: US8854746B2/embodiment-2
- source: US8854746B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.08
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.75 mm at f/2.08, with a
half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.238 | air | stop |
| 2 | 1.748 | 0.604 | 1.544 / 55.9 | element 1, asphere |
| 3 | -317.089 | 0.138 | air | asphere |
| 4 | -15.32 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 4.717 | 0.262 | air | asphere |
| 6 | 5.074 | 0.603 | 1.535 / 55.7 | element 3, asphere |
| 7 | -147.096 | 0.364 | air | asphere |
| 8 | -2.227 | 0.472 | 1.583 / 30.2 | element 4, asphere |
| 9 | -1.372 | 0.199 | air | asphere |
| 10 | 5.464 | 0.87 | 1.64 / 23.3 | element 5, asphere |
| 11 | 1.45 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.442 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.8736 | 1.3597E-01 | -8.0289E-02 | 1.1225E-01 | -1.768E-01 | 1.764E-01 | -8.3496E-02 | 0 |
| 3 | 20 | -1.0285E-02 | 4.62E-02 | -8.5551E-02 | 5.4664E-02 | -1.0162E-01 | 4.91E-02 | 0 |
| 4 | 20 | -7.582E-02 | 2.5217E-01 | -4.6358E-01 | 5.0292E-01 | -4.1504E-01 | 1.666E-01 | 0 |
| 5 | 14.936 | -1.4931E-01 | 3.2479E-01 | -5.6948E-01 | 6.2597E-01 | -4.1229E-01 | 1.3959E-01 | 0 |
| 6 | -90 | -7.0856E-02 | -8.6337E-02 | 1.3212E-01 | -1.7947E-01 | 9.9593E-02 | 0 | 0 |
| 7 | -10 | -6.9795E-02 | -1.0254E-01 | 7.3168E-02 | -3.694E-02 | 6.8491E-03 | 0 | 0 |
| 8 | -42.943 | -3.9339E-01 | 7.4355E-01 | -1.537E+00 | 1.6503E+00 | -8.3623E-01 | 1.6116E-01 | 0 |
| 9 | -8.9291 | -5.098E-01 | 8.2643E-01 | -1.1566E+00 | 9.6455E-01 | -3.9963E-01 | 6.5588E-02 | 0 |
| 10 | -1.029 | -3.8E-01 | 4.1834E-01 | -4.6371E-01 | 3.8558E-01 | -1.9896E-01 | 5.3687E-02 | -5.6854E-03 |
| 11 | -8.0846 | -8.1561E-02 | 3.1509E-02 | -9.3893E-03 | 1.9077E-03 | -3.2232E-04 | 3.6431E-05 | -1.7307E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.53 | mm | 0.0442 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.18 | mm | 0.0734 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.08 | mm | 0.0406 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.37 | mm | 0.027 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
