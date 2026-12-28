# Miniature camera lens, 5 elements, 4.85 mm, f/2.45

- lens: US8488259B2/embodiment-2
- source: US8488259B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.85
- f_number: 2.45
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.85 mm at f/2.45, with a
half field of 30.3 degrees.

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
- Half field: 30.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.59505 | 0.689 | 1.544 / 55.9 | element 1, asphere |
| 2 | -44.8755 | -0.003 | air | asphere |
| 3 | infinity | 0.105 | air | stop |
| 4 | -25 | 0.326 | 1.632 / 23.4 | element 2, asphere |
| 5 | 4.2672 | 0.21 | air | asphere |
| 6 | infinity | 0.422 | air |  |
| 7 | -2.86636 | 0.422 | 1.632 / 23.4 | element 3, asphere |
| 8 | -4.103 | -0.272 | air | asphere |
| 9 | infinity | 0.487 | air |  |
| 10 | -2.77192 | 0.843 | 1.544 / 55.9 | element 4, asphere |
| 11 | -0.86472 | -0.687 | air | asphere |
| 12 | infinity | 0.915 | air |  |
| 13 | -2.80028 | 0.4 | 1.53 / 55.8 | element 5, asphere |
| 14 | 1.73165 | 0.7 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.749 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.59868 | 1.88908E-01 | -1.39518E-01 | 1.01088E-01 | -6.07834E-02 | 1.66607E-02 | -8.14078E-03 |
| 2 | 1 | -2.079E-02 | 4.0645E-02 | -1.27051E-01 | 1.45159E-01 | -9.52121E-02 | 2.35735E-02 |
| 4 | -14.7513 | 3.59197E-02 | -1.36732E-03 | 1.21793E-01 | -3.16396E-01 | 3.80129E-01 | -1.57284E-01 |
| 5 | 0.00000000000000139767 | 5.8911E-02 | 1.41823E-02 | 5.73711E-02 | -9.41661E-02 | 1.37616E-01 | -3.68184E-02 |
| 7 | -14.5788 | -2.1572E-01 | -1.00347E-01 | 1.7136E-01 | -1.85988E-01 | 1.06062E-01 | 0 |
| 8 | 1 | -8.11479E-02 | -6.52166E-02 | 7.20277E-02 | -1.72256E-02 | 3.896E-03 | 0 |
| 10 | 2.38885 | -4.95464E-03 | 6.92739E-02 | -9.51186E-02 | 9.98295E-02 | -4.93576E-02 | 8.98388E-03 |
| 11 | -3.32033 | -9.65746E-02 | 9.03937E-02 | -5.77547E-02 | 2.37241E-02 | -4.47898E-03 | -1.19601E-05 |
| 13 | -36.1059 | -1.94296E-02 | -1.96532E-02 | 7.3492E-03 | -4.43711E-04 | -1.71125E-04 | -2.2336E-06 |
| 14 | -14.846 | -5.28875E-02 | 1.1489E-02 | -3.09288E-03 | 5.9648E-04 | -7.12886E-05 | 2.83766E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.85 | mm | 0.0194 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.74 | mm | 0.0459 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -17.34 | mm | 0.139 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.96 | mm | 0.0157 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
