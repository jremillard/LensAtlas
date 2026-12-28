# Miniature camera lens, 5 elements, 2.88 mm, f/2.1

- lens: US8717687B2/embodiment-11
- source: US8717687B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.1
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.88 mm at f/2.1, with a half field of 37.7
degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.70206 | 0.544 | 1.544 / 55.9 | element 1, asphere |
| 2 | -9.3 | 0.07 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | -4.3943 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | -21.5641 | 0.181 | air | asphere |
| 6 | 13.2529 | 0.266 | 1.64 / 23.3 | element 3, asphere |
| 7 | 4.1071 | 0.166 | air | asphere |
| 8 | -2.39845 | 0.741 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.6944 | 0.271 | air | asphere |
| 10 | 15.3274 | 0.32 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.91186 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -17.4813 | 3.70775E-01 | -6.62183E-01 | 8.13878E-01 | -5.38015E-01 | -1.09322E-01 | 1.95792E-01 | 0 |
| 2 | 39.628 | 5.80779E-02 | -1.16752E-01 | -3.83223E-01 | 1.60306E+00 | -2.45244E+00 | 1.41639E+00 | 0 |
| 4 | -79.8755 | 8.85667E-02 | -1.96651E-01 | 6.82721E-01 | -2.11159E+00 | 5.18913E+00 | -4.51671E+00 | 0 |
| 5 | 60.1826 | 2.49009E-03 | -5.62739E-01 | 1.47589E+00 | -1.76405E+00 | 2.95508E+00 | -1.14527E+00 | 0 |
| 6 | -22.4526 | -6.6341E-01 | 6.16472E-01 | -5.68899E+00 | 1.46955E+01 | -9.86865E+00 | 0 | 0 |
| 7 | 2.04883 | -3.53352E-01 | 7.28882E-01 | -3.13024E+00 | 7.6791E+00 | -1.00295E+01 | 6.92624E+00 | -2.06552E+00 |
| 8 | -17.3575 | -1.84682E-01 | 8.81343E-01 | -1.44652E+00 | 1.1972E+00 | -3.86677E-01 | -4.07867E-02 | 0 |
| 9 | -3.01466 | -3.76926E-01 | 4.47578E-01 | -4.8085E-01 | 4.87654E-01 | -1.65989E-01 | 0 | 0 |
| 10 | -0.929334 | -2.52764E-01 | 1.56983E-01 | -2.74686E-02 | -3.85036E-02 | 2.50084E-02 | -4.23134E-03 | 0 |
| 11 | -6.33128 | -2.04917E-01 | 1.51855E-01 | -8.52143E-02 | 2.87584E-02 | -5.55777E-03 | 4.69176E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.69 | mm | 0.0215 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.68 | mm | 0.0694 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.41 | mm | 0.0753 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.56 | mm | 0.0125 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.8 | mm | 0.051 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
