# Miniature camera lens, 5 elements, 2.93 mm, f/2.4

- lens: US8675289B2/embodiment-8
- source: US8675289B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.4
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.93 mm at f/2.4, with a
half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.136 | air | stop |
| 2 | 1.33086 | 0.358 | 1.542 / 62.9 | element 1, asphere |
| 3 | 3.6681 | 0.184 | air | asphere |
| 4 | 3.3819 | 0.255 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.95835 | 0.139 | air | asphere |
| 6 | -46.5116 | 0.489 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.35384 | 0.339 | air | asphere |
| 8 | -0.55178 | 0.255 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.85654 | 0.048 | air | asphere |
| 10 | 1.33531 | 0.83 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.22394 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.118886 | -4.51561E-03 | 1.2496E-01 | -4.10745E-01 | 8.1955E-01 | -1.10184E+00 | 8.55184E-02 | 0 |
| 3 | 5.17076 | -1.95137E-01 | 1.31765E-01 | -3.28163E-01 | -4.34715E-01 | 2.45857E-02 | -1.22676E-01 | 0 |
| 4 | -7.79668 | -5.56153E-01 | 4.54261E-01 | -1.43092E+00 | 7.83324E-01 | -4.66058E-02 | 7.84948E-02 | 0 |
| 5 | -13.611 | -2.98673E-01 | 2.75708E-01 | -6.23782E-01 | 3.09414E-01 | -3.73841E-02 | 1.5283E-02 | 0 |
| 6 | -1 | -2.0419E-01 | -1.10698E-02 | 6.2358E-01 | -2.55028E-01 | -1.70491E+00 | 2.94968E+00 | -1.818E+00 |
| 7 | 1.08617 | -2.00674E-02 | -2.90825E-02 | 1.18238E-01 | 7.30965E-01 | -4.52101E-01 | -2.83937E-05 | 0 |
| 8 | -3.02616 | -8.84415E-02 | -7.59129E-01 | 1.50195E+00 | -1.17097E+00 | 8.81111E-02 | 4.02431E-01 | -4.23905E-01 |
| 9 | -0.659819 | 3.61702E-01 | -3.73477E-01 | 1.28976E-01 | 2.24378E-01 | -1.10867E-01 | -1.48607E-01 | 1.15479E-01 |
| 10 | -16.3395 | -2.34644E-01 | 9.9519E-02 | -4.99189E-02 | 1.23836E-02 | 5.54177E-03 | -5.10504E-04 | -5.8923E-04 |
| 11 | -7.0673 | -9.43344E-02 | 4.07924E-02 | -1.84785E-02 | 5.4333E-03 | -9.89588E-04 | 9.09876E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.65 | mm | 0.0292 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.82 | mm | 0.0626 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.58 | mm | 0.133 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
