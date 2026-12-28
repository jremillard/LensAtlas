# Miniature camera lens, 5 elements, 3.25 mm, f/2.8

- lens: US8369027B2/embodiment-8
- source: US8369027B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.25
- f_number: 2.8
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.25 mm at f/2.8, with a
half field of 35.5 degrees.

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
| 1 | 1.40019 | 0.437 | 1.544 / 55.9 | element 1, asphere |
| 2 | -13.7474 | 0.007 | air | asphere |
| 3 | infinity | 0.073 | air | stop |
| 4 | -10.7527 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 7.3994 | 0.443 | air | asphere |
| 6 | -3.1787 | 0.282 | 1.634 / 23.8 | element 3, asphere |
| 7 | -73.2182 | 0.08 | air | asphere |
| 8 | -4.2654 | 0.779 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.60301 | 0.123 | air | asphere |
| 10 | -3.8086 | 0.365 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.84933 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.563 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.70629 | 2.7054E-01 | -5.03314E-01 | 3.74442E-01 | -2.2361E-01 | -9.63234E-01 | 8.34005E-01 | 8.68585E-01 |
| 2 | -39 | -3.79137E-01 | 1.06239E+00 | -2.3995E+00 | 3.03485E+00 | -3.22895E+00 | 5.59443E+00 | -2.61361E+00 |
| 4 | -59 | -2.98199E-01 | 1.86457E+00 | -4.66022E+00 | 6.09959E+00 | 1.32704E+01 | -7.85519E+01 | 1.14018E+02 |
| 5 | 33.6333 | -7.01875E-02 | 2.36102E-01 | 1.15465E+00 | -6.10284E+00 | 3.93347E+00 | 1.0544E+01 | -9.44151E+00 |
| 6 | 15.365 | -4.10122E-01 | -4.33309E-01 | 3.10406E-01 | 1.08105E+00 | -2.77856E+00 | 2.08785E-01 | 0 |
| 7 | 50 | -4.87278E-01 | 4.21532E-01 | -6.33554E-01 | 9.62464E-01 | -5.19087E-01 | 8.13824E-02 | 0 |
| 8 | -49 | -4.78857E-01 | 1.0267E+00 | -1.19706E+00 | 1.10438E+00 | -6.88343E-01 | 2.25676E-01 | -7.57853E-02 |
| 9 | -3.13337 | -3.43834E-01 | 4.8734E-01 | -4.17127E-01 | 4.12092E-01 | -2.25199E-01 | 2.70756E-02 | 3.92248E-03 |
| 10 | 0 | 2.36117E-04 | 1.56983E-02 | 3.19768E-02 | -4.59248E-02 | 2.91755E-02 | -9.79432E-03 | 1.31929E-03 |
| 11 | -8.14347 | -1.48647E-01 | 1.19926E-01 | -7.04255E-02 | 2.64255E-02 | -5.49264E-03 | 4.67668E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.25 | mm | 0.013 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.36 | mm | 0.0189 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.88 | mm | 0.055 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.25 | mm | 0.042 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.24 | mm | 0.00992 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
