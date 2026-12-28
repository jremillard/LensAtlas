# Miniature camera lens, 6 elements, 3.43 mm, f/2.22

- lens: US10330891B2/embodiment-7
- source: US10330891B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.43
- f_number: 2.22
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens assembly,
image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.43 mm at f/2.22, with a half field of 40 degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.069 | air | stop |
| 2 | 2.549 | 0.4 | 1.544 / 55.9 | element 1, asphere |
| 3 | 16.883 | 0.03 | air | asphere |
| 4 | 15.699 | 0.506 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.294 | 0.05 | air | asphere |
| 6 | 3.759 | 0.24 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.721 | 0.388 | air | asphere |
| 8 | 7.16 | 0.313 | 1.583 / 30.2 | element 4, asphere |
| 9 | 7.984 | 0.338 | air | asphere |
| 10 | -76.201 | 0.636 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.481 | 0.123 | air | asphere |
| 12 | 4.955 | 0.62 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.935 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.338 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.6336 | -4.4279E-02 | -4.118E-02 | -9.8324E-02 | 1.2782E-01 | -4.343E-03 | -3.5159E-02 | 0 |
| 3 | -50 | -3.3447E-01 | 4.6442E-01 | -3.0521E-02 | -3.082E-01 | 5.672E-02 | 9.2771E-02 | 0 |
| 4 | -40.466 | -2.3962E-01 | 5.0294E-01 | 1.782E-01 | -8.5788E-01 | 6.0241E-01 | -1.2805E-01 | 0 |
| 5 | -64.95 | -2.3449E-01 | 7.002E-01 | -1.6415E+00 | 2.2749E+00 | -1.6318E+00 | 4.5587E-01 | 0 |
| 6 | -14.713 | -1.5096E-01 | 3.6813E-01 | -1.0291E+00 | 1.5219E+00 | -1.0734E+00 | 2.8641E-01 | 0 |
| 7 | 0.34805 | -2.12E-01 | 2.998E-01 | -5.5722E-01 | 6.6474E-01 | -4.016E-01 | 9.5013E-02 | 0 |
| 8 | -0.40189 | -8.5317E-02 | -1.3189E-01 | 4.3396E-01 | -5.4457E-01 | 3.2042E-01 | -7.0672E-02 | 0 |
| 9 | 5.1358 | -4.8393E-02 | -2.5843E-01 | 3.7979E-01 | -2.4547E-01 | 3.9778E-02 | 2.6315E-02 | -7.6246E-03 |
| 10 | -1.0001 | 1.9451E-01 | -2.6108E-01 | 1.1326E-01 | 9.6863E-03 | -3.4904E-02 | 1.3453E-02 | -1.5651E-03 |
| 11 | -2.2364 | 2.2585E-01 | -2.1238E-01 | 4.7545E-02 | 2.3321E-02 | -1.3014E-02 | 2.1489E-03 | -1.1816E-04 |
| 12 | -90 | -1.8724E-01 | 3.6746E-02 | -9.5437E-02 | 1.0472E-01 | -4.285E-02 | 7.8329E-03 | -5.4547E-04 |
| 13 | -4.92 | -1.0117E-01 | 4.331E-02 | -1.4819E-02 | 3.645E-03 | -5.856E-04 | 5.2083E-05 | -1.9212E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.43 | mm | 0.0137 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.46 | mm | 0.0437 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.05 | mm | 0.0404 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.05 | mm | 0.0404 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 104.29 | mm | 0.834 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.77 | mm | 0.0222 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.24 | mm | 0.0179 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
