# Miniature camera lens, 5 elements, 3.79 mm, f/2.5

- lens: US8736977B2/embodiment-4
- source: US8736977B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.79
- f_number: 2.5
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.79 mm at f/2.5, with a
half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.049 | air | stop |
| 2 | 1.83843 | 0.674 | 1.535 / 56.3 | element 1, asphere |
| 3 | 21.8389 | 0.429 | air | asphere |
| 4 | -3.1287 | 0.247 | 1.634 / 23.8 | element 2, asphere |
| 5 | -15.505 | 0.101 | air | asphere |
| 6 | -39.096 | 0.352 | 1.544 / 55.9 | element 3, asphere |
| 7 | -6.9162 | 0.379 | air | asphere |
| 8 | -3.3429 | 0.61 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.30068 | 0.03 | air | asphere |
| 10 | 3.1941 | 0.897 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.05762 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.70729 | 3.39652E-02 | -1.72639E-02 | 3.12824E-02 | -4.97583E-02 | 0 | 0 | 0 |
| 3 | -20 | -3.13065E-02 | -5.91119E-02 | 1.78722E-02 | -6.66785E-02 | 0 | 0 | 0 |
| 4 | 1 | -6.54971E-02 | -7.79963E-02 | -5.27914E-02 | 0 | 0 | 0 | 0 |
| 5 | 1 | -1.86076E-02 | 1.65278E-02 | -2.93243E-02 | 0 | 0 | 0 | 0 |
| 6 | 1 | -7.90819E-02 | 9.37294E-02 | -3.15973E-02 | -2.13321E-03 | 0 | 0 | 0 |
| 7 | -20 | -4.92684E-02 | -1.47426E-02 | -5.83342E-03 | 1.8111E-02 | 0 | 0 | 0 |
| 8 | 0.942628 | 2.10379E-01 | -2.01826E-01 | 1.22304E-01 | -4.77339E-02 | 7.93766E-03 | 0 | 0 |
| 9 | -3.7027 | -6.84481E-03 | 9.66812E-03 | 7.12341E-03 | -9.39572E-03 | 7.74229E-03 | -3.16065E-03 | 4.464E-04 |
| 10 | -1.43721 | -2.00296E-01 | 6.2556E-02 | -9.51973E-03 | 2.07884E-03 | -3.45621E-04 | -2.4975E-05 | 0 |
| 11 | -4.68454 | -7.02224E-02 | 2.33622E-02 | -5.59632E-03 | 6.98537E-04 | -3.49079E-05 | -4.66096E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.79 | mm | 0.0152 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.23 | mm | 0.0498 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.38 | mm | 0.123 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.46 | mm | 0.0277 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
