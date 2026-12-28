# Miniature camera lens, 4 elements, 1.83 mm, f/2.45

- lens: US8760776B2/embodiment-2
- source: US8760776B2
- example: Embodiment 2, TABLE-US-00003 in text.md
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
| 1 | infinity | -0.085 | air | stop |
| 2 | 0.7376 | 0.339 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.4548 | 0.108 | air | asphere |
| 4 | -40 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.1315 | 0.152 | air | asphere |
| 6 | -1.96365 | 0.382 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.38061 | 0.045 | air | asphere |
| 8 | -89.285714 | 0.2 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.442332 | 0.3 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.309 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.421401 | 1.40093E-01 | -1.69183E+00 | 1.63735E+01 | -8.41605E+01 | 0 | 0 | 0 |
| 3 | -72.0801 | -7.28454E-01 | -4.37255E+00 | -2.27535E-01 | -1.31259E+01 | 0 | 0 | 0 |
| 4 | 1 | -1.95851E+00 | -3.25869E+00 | -1.95248E+01 | 2.7833E+02 | -5.42223E+02 | 0 | 0 |
| 5 | 15.6204 | -7.43681E-01 | -2.53624E+00 | 1.20808E+01 | 0 | 0 | 0 | 0 |
| 6 | 14.7558 | 7.59983E-01 | 6.15507E-01 | 2.8405E+01 | -3.71676E+02 | 1.7639E+03 | -3.85025E+03 | 2.82114E+03 |
| 7 | -4.03453 | -5.98845E-01 | 2.91641E+00 | 1.39758E+01 | -4.9536E+01 | -2.37767E+01 | 2.00428E+02 | -1.73128E+02 |
| 8 | 1 | -7.45617E-01 | 2.44634E+00 | -4.27448E+00 | 6.21852E+00 | -7.00715E+00 | 4.72589E+00 | -1.3508E+00 |
| 9 | -7.99008 | -1.02207E+00 | 2.87904E+00 | -6.60847E+00 | 1.01685E+01 | -9.97783E+00 | 5.65782E+00 | -1.37835E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.19 | mm | 0.0255 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.81 | mm | 0.00648 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
