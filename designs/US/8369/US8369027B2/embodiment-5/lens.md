# Miniature camera lens, 5 elements, 3.22 mm, f/2.8

- lens: US8369027B2/embodiment-5
- source: US8369027B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.22
- f_number: 2.8
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.22 mm at f/2.8, with a
half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.108 | air | stop |
| 2 | 1.35974 | 0.469 | 1.535 / 56.3 | element 1, asphere |
| 3 | -94.5805 | 0.052 | air | asphere |
| 4 | 64.9301 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.9995 | 0.42 | air | asphere |
| 6 | -2.8386 | 0.251 | 1.634 / 23.8 | element 3, asphere |
| 7 | -95.5224 | 0.078 | air | asphere |
| 8 | -5.939 | 0.758 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.59311 | 0.189 | air | asphere |
| 10 | -2.38701 | 0.283 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.90016 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.454 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.0842 | 2.92689E-01 | -4.37362E-01 | 2.94062E-01 | -1.84393E-01 | -8.9329E-01 | 1.03635E+00 | -5.47096E-03 |
| 3 | 37.125 | -4.51557E-01 | 1.34542E+00 | -2.64066E+00 | 2.7533E+00 | -1.91786E+00 | 1.49388E+00 | 6.65262E-08 |
| 4 | 95.9063 | -3.84043E-01 | 2.05106E+00 | -4.05797E+00 | 4.27879E+00 | 1.34808E+00 | -4.51671E+00 | 5.16376E-08 |
| 5 | 40.7822 | -2.09728E-02 | 2.85486E-02 | 1.57366E+00 | -3.7866E+00 | 3.44998E+00 | -1.14527E+00 | 5.9385E-08 |
| 6 | 12.5837 | -2.51313E-01 | -5.70087E-01 | 3.88055E-01 | 2.46156E+00 | -1.89729E+00 | -6.67712E-03 | 0 |
| 7 | -48.4375 | -4.32233E-01 | 3.71025E-01 | -6.02643E-01 | 1.0154E+00 | -5.13526E-01 | -1.16024E-02 | 0 |
| 8 | -11.6488 | -4.76871E-01 | 1.02873E+00 | -1.22237E+00 | 1.08665E+00 | -6.85338E-01 | 2.46794E-01 | -5.2032E-02 |
| 9 | -2.91635 | -3.78268E-01 | 4.78088E-01 | -4.12211E-01 | 4.18492E-01 | -2.21587E-01 | 2.91292E-02 | 4.15633E-03 |
| 10 | 0 | 1.66625E-02 | 9.83717E-03 | 3.31263E-02 | -4.61935E-02 | 2.93474E-02 | -9.7954E-03 | 1.34119E-03 |
| 11 | -8.95189 | -1.70531E-01 | 1.32212E-01 | -7.28294E-02 | 2.61277E-02 | -5.48836E-03 | 4.87703E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.22 | mm | 0.0129 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.56 | mm | 0.0685 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.62 | mm | 0.037 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.15 | mm | 0.0092 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.17 | mm | 0.00936 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
