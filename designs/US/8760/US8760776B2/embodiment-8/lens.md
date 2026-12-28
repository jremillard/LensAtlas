# Miniature camera lens, 4 elements, 2.03 mm, f/2.47

- lens: US8760776B2/embodiment-8
- source: US8760776B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.03
- f_number: 2.47
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly having four lenses". It has 4 elements and 8 aspheric surfaces. The focal length is 2.03 mm
at f/2.47, with a half field of 33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02 | air | stop |
| 2 | 1.63644 | 0.41 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.18364 | 0.05 | air | asphere |
| 4 | -6.9377 | 0.29 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.57578 | 0.287 | air | asphere |
| 6 | -1.32658 | 0.5 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.44361 | 0.05 | air | asphere |
| 8 | -81.9672 | 0.321 | 1.53 / 55.8 | element 4, asphere |
| 9 | 0.5786 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.63294 | -1.50737E-01 | -8.49213E-01 | -4.9003E-01 | -8.61185E+00 | 0 | 0 | 0 |
| 3 | -24.7945 | -1.06388E+00 | 1.60885E+00 | -6.02775E+00 | 6.11792E+00 | 0 | 0 | 0 |
| 4 | 85.7803 | 7.76085E-01 | -7.32485E+00 | 3.60153E+01 | -9.46959E+01 | 1.10315E+02 | 0 | 0 |
| 5 | -10.6905 | 4.71841E-01 | -2.2196E+00 | 8.13537E+00 | -8.72953E+00 | 0 | 0 | 0 |
| 6 | -0.0283924 | -8.88681E-02 | -1.83895E+00 | 1.38118E+01 | -7.79581E+01 | 4.62536E+02 | -1.14086E+03 | 9.43168E+02 |
| 7 | -3.48968 | -1.19041E+00 | 2.66234E+00 | -3.61996E+00 | -3.91074E+00 | 2.28557E+01 | 1.97434E+01 | -5.7798E+01 |
| 8 | -90 | -4.72397E-01 | 6.62598E-01 | -2.69361E-01 | -1.2114E-01 | -4.0372E-02 | 3.27788E-01 | -1.70769E-01 |
| 9 | -8.01939 | -4.97947E-01 | 7.5778E-01 | -9.37072E-01 | 6.06489E-01 | -8.00114E-02 | -1.25309E-01 | 5.13624E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.03 | mm | 0.00812 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.33 | mm | 0.0106 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.02 | mm | 0.00816 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.08 | mm | 0.00864 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
