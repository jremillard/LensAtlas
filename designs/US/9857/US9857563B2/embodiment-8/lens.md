# Miniature camera lens, 6 elements, 6.47 mm, f/2.4

- lens: US9857563B2/embodiment-8
- source: US9857563B2
- example: Embodiment 8, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.47
- f_number: 2.4
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image system, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 6.47 mm at f/2.4, with a half field of 21 degrees.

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
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.662 | air | stop |
| 2 | 1.686 | 1.105 | 1.544 / 56 | element 1, asphere |
| 3 | -28.254 | 0.199 | air | asphere |
| 4 | 9.989 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.022 | 0.387 | air | asphere |
| 6 | -3.856 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 9.338 | 0.079 | air | asphere |
| 8 | 2.484 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 9 | 5.376 | 1.16 | air | asphere |
| 10 | -9.013 | 0.31 | 1.544 / 56 | element 5, asphere |
| 11 | 5.511 | 0.073 | air | asphere |
| 12 | -19.843 | 1.031 | 1.66 / 20.4 | element 6, asphere |
| 13 | -11.497 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.29071 | 7.4082E-03 | 7.7039E-04 | 1.5402E-03 | 0 | 0 | 0 | 0 |
| 3 | 61.14 | 3.2309E-02 | -3.1718E-02 | 2.2129E-02 | -6.1858E-03 | 0 | 0 | 0 |
| 4 | 30.962 | 6.6831E-03 | -1.0527E-01 | 1.0563E-01 | -2.9926E-02 | 0 | 0 | 0 |
| 5 | -2.2707 | 4.2087E-02 | -7.6584E-02 | -2.8711E-02 | 9.8376E-02 | -2.3397E-02 | 0 | 0 |
| 6 | -1.9165 | 3.3887E-01 | -3.083E-01 | -1.8248E-01 | 1.8875E-01 | 1.7795E-01 | -1.4176E-01 | 0 |
| 7 | 27.293 | -1.2946E-01 | 1.2408E+00 | -2.9588E+00 | 3.1339E+00 | -1.5457E+00 | 2.9461E-01 | 0 |
| 8 | 2.8904 | -6.5627E-01 | 1.4419E+00 | -1.7538E+00 | 1.1958E+00 | -4.1578E-01 | 4.7058E-02 | 0 |
| 9 | -2.8816 | -2.1981E-01 | 2.6044E-01 | 1.4883E-01 | -2.4547E-01 | 7.6105E-02 | -3.6991E-03 | 0 |
| 10 | 10.539 | -3.4059E-01 | 2.7825E-01 | -1.4147E-01 | 5.1473E-02 | -1.0764E-02 | 9.1123E-04 | 0 |
| 11 | 2.0864 | -2.2843E-01 | 1.3475E-01 | -3.8761E-02 | 1.6667E-03 | 1.2481E-03 | -2.0258E-04 | 7.8882E-06 |
| 12 | -41.499 | 5.6855E-02 | -6.7791E-02 | 4.0292E-02 | -1.2988E-02 | 2.0342E-03 | -1.1073E-04 | -1.7932E-06 |
| 13 | -40.554 | -3.8733E-02 | 5.9812E-02 | -4.9474E-02 | 2.0022E-02 | -4.294E-03 | 4.6858E-04 | -2.0458E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.47 | mm | 0.0259 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.96 | mm | 0.0237 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.65 | mm | 0.0532 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.24 | mm | 0.0339 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.95 | mm | 0.0556 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.23 | mm | 0.0498 | printed | TABLE-US-00028 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 39.48 | mm | 0.316 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
