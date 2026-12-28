# Miniature camera lens, 4 elements, 1.83 mm, f/2.45

- lens: US8760776B2/embodiment-5
- source: US8760776B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.83
- f_number: 2.45
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly having four lenses". It has 4 elements and 8 aspheric surfaces. The focal length is 1.83 mm
at f/2.45, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.084 | air | stop |
| 2 | 0.73989 | 0.337 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.93534 | 0.101 | air | asphere |
| 4 | 9.7835 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.82068 | 0.163 | air | asphere |
| 6 | -1.98192 | 0.38 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.38305 | 0.046 | air | asphere |
| 8 | -89.2857 | 0.2 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.44603 | 0.3 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.511975 | 1.60088E-01 | -1.54921E+00 | 1.54961E+01 | -7.99874E+01 | 0 | 0 | 0 |
| 3 | -65.5708 | -7.44096E-01 | -4.54269E+00 | -5.06354E-01 | -7.25005E+00 | 0 | 0 | 0 |
| 4 | -90 | -2.07804E+00 | -3.28396E+00 | -2.1955E+01 | 2.92651E+02 | -5.50671E+02 | 0 | 0 |
| 5 | 10.757 | -8.82212E-01 | -2.47658E+00 | 1.21935E+01 | 0 | 0 | 0 | 0 |
| 6 | 14.9162 | 7.0245E-01 | 1.0235E+00 | 2.74174E+01 | -3.72519E+02 | 1.77589E+03 | -3.87694E+03 | 2.8214E+03 |
| 7 | -4.0287 | -5.96867E-01 | 2.93136E+00 | 1.40309E+01 | -4.96786E+01 | -2.3953E+01 | 2.00729E+02 | -1.72774E+02 |
| 8 | -90 | -7.45617E-01 | 2.44634E+00 | -4.27448E+00 | 6.21852E+00 | -7.00715E+00 | 4.72589E+00 | -1.3508E+00 |
| 9 | -7.98775 | -1.02207E+00 | 2.87904E+00 | -6.60847E+00 | 1.01685E+01 | -9.97783E+00 | 5.65782E+00 | -1.37835E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.56 | mm | 0.0285 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.81 | mm | 0.00648 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.81 | mm | 0.00648 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
