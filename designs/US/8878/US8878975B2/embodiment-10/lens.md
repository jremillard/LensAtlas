# Miniature camera lens, 4 elements, 2.29 mm, f/2.4

- lens: US8878975B2/embodiment-10
- source: US8878975B2
- example: Embodiment 10, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.29
- f_number: 2.4
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image optical lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.29 mm at f/2.4, with a half field
of 36.9 degrees.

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
| 1 | infinity | -0.053 | air | stop |
| 2 | 1.31523 | 0.424 | 1.544 / 55.9 | element 1, asphere |
| 3 | -35.7143 | 0.189 | air | asphere |
| 4 | -8.0645 | 0.353 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.4431 | 0.16 | air | asphere |
| 6 | -2.28355 | 0.533 | 1.535 / 56.3 | element 3, asphere |
| 7 | -0.52303 | 0.03 | air | asphere |
| 8 | 3.7738 | 0.38 | 1.535 / 56.3 | element 4, asphere |
| 9 | 0.53579 | 0.5 | air | asphere |
| 10 | infinity | 0.15 | 1.517 / 64.2 |  |
| 11 | infinity | 0.358 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.77933 | -3.07601E-02 | -2.40251E-01 | -3.98509E-01 | -2.80753E+00 | 0 | 0 | 0 |
| 3 | 1 | -5.25746E-01 | -7.56583E-01 | 7.31066E-01 | -6.09348E-01 | 0 | 0 | 0 |
| 4 | -20 | -7.67155E-01 | 2.78844E-02 | -4.71066E+00 | 2.80583E+01 | -3.14936E+01 | 0 | 0 |
| 5 | 1 | -1.97613E-01 | 2.08185E-01 | -9.69476E-01 | 2.05625E+00 | 0 | 0 | 0 |
| 6 | -1.85524 | 2.50881E-01 | 7.97272E-02 | 3.11408E+00 | -2.21498E+01 | 5.68342E+01 | -7.10715E+01 | 3.64912E+01 |
| 7 | -3.24063 | -2.34756E-01 | 1.68561E-01 | 1.85265E+00 | -2.72228E+00 | -7.03691E-01 | 3.52079E+00 | -1.79025E+00 |
| 8 | -20 | -3.78338E-01 | 5.30853E-01 | -6.10509E-01 | 4.12563E-01 | -1.86642E-01 | 1.12849E-01 | -4.14538E-02 |
| 9 | -5.24407 | -3.61337E-01 | 6.11547E-01 | -7.99002E-01 | 6.69024E-01 | -3.42737E-01 | 9.68654E-02 | -1.14766E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.29 | mm | 0.00916 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.34 | mm | 0.0187 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.43 | mm | 0.0354 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.15 | mm | 0.0092 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.22 | mm | 0.00976 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
