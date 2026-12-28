# Miniature camera lens, 5 elements, 3.7 mm, f/2.4

- lens: US9207435B2/embodiment-8
- source: US9207435B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.4
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length is
3.7 mm at f/2.4, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.391 | 0.521 | 1.544 / 55.9 | element 1, asphere |
| 2 | 20.933 | 0.032 | air | asphere |
| 3 | infinity | 0.037 | air | stop |
| 4 | -16.187 | 0.202 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.751 | 0.431 | air | asphere |
| 6 | 5.313 | 0.267 | 1.607 / 26.6 | element 3, asphere |
| 7 | 7.547 | 0.553 | air | asphere |
| 8 | -10.56 | 0.4 | 1.632 / 23.4 | element 4, asphere |
| 9 | 15.261 | 0.05 | air | asphere |
| 10 | 1.611 | 0.956 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.423 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.296 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.059134 | -2.3601E-02 | 1.0175E-01 | -3.8078E-01 | 5.22E-01 | -3.4662E-01 | -3.9034E-03 | 0 |
| 2 | -1 | -5.892E-02 | -2.3133E-01 | 1.1755E+00 | -2.2818E+00 | 1.93E+00 | -6.5437E-01 | 0 |
| 4 | -17.363 | -5.5E-02 | 1.016E-01 | 7.1023E-01 | -1.8645E+00 | 1.8799E+00 | -6.8877E-01 | 0 |
| 5 | 5 | 5.4103E-03 | 2.1092E-01 | -2.8395E-02 | 3.2726E-02 | -4.3682E-01 | 5.0594E-01 | 0 |
| 6 | 4.1156 | -1.6703E-01 | -2.2713E-01 | -9.9135E-02 | 3.1783E+00 | -9.0221E+00 | 1.0195E+01 | -4.1666E+00 |
| 7 | 2.8907 | -1.4054E-01 | -1.4953E-02 | -8.4188E-01 | 2.9826E+00 | -4.5562E+00 | 3.2984E+00 | -9.0163E-01 |
| 8 | 5 | 3.917E-01 | -7.5113E-01 | 7.9092E-01 | -5.9565E-01 | 2.6294E-01 | -6.2139E-02 | 6.657E-03 |
| 9 | -1 | 1.341E-01 | -1.8473E-01 | 1.1464E-01 | -5.835E-02 | 2.0971E-02 | -4.1776E-03 | 3.3625E-04 |
| 10 | -1.4582 | -3.9409E-01 | 2.5338E-01 | -1.0107E-01 | 2.6105E-02 | -4.1735E-03 | 3.7651E-04 | -1.4766E-05 |
| 11 | -3.169 | -1.7822E-01 | 1.1037E-01 | -5.4601E-02 | 1.7621E-02 | -3.366E-03 | 3.4152E-04 | -1.4059E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.71 | mm | 0.0217 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.73 | mm | 0.0458 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 28.28 | mm | 0.226 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.82 | mm | 0.0786 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 28.35 | mm | 0.227 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
