# Miniature camera lens, 5 elements, 1.77 mm, f/1.95

- lens: US8649113B1/table-9
- source: US8649113B1
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.77
- f_number: 1.95
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.77 mm at f/1.95, with a
half field of 40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.865 | 0.22 | 1.722 / 29.2 | element 1, asphere |
| 2 | 1.5 | 0.114 | air | asphere |
| 3 | infinity | -0.058 | air | stop |
| 4 | 1.161 | 0.402 | 1.544 / 55.9 | element 2, asphere |
| 5 | -5.362 | 0.233 | air | asphere |
| 6 | -2.576 | 0.22 | 1.64 / 23.3 | element 3, asphere |
| 7 | 3.555 | 0.075 | air | asphere |
| 8 | -2.865 | 0.58 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.553 | 0.03 | air | asphere |
| 10 | 1.011 | 0.362 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.462 | 0.45 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.169 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0222 | 5.1907E-03 | 3.9131E-01 | -1.8086E+00 | 4.5104E+00 | -3.8141E+00 | 0 | 0 |
| 2 | -1.968 | 9.5066E-02 | -4.1732E-01 | 9.432E+00 | -4.1262E+01 | 9.9756E+01 | 0 | 0 |
| 4 | -3.3757 | 9.8436E-02 | -5.9664E-01 | 3.0059E+00 | -4.1252E+00 | 0 | 0 | 0 |
| 5 | -28.01 | -7.748E-01 | 4.7749E-01 | -7.1787E+00 | 1.4131E+01 | 0 | 0 | 0 |
| 6 | -22.07 | -2.1094E+00 | 1.9799E+00 | -2.0062E+01 | 9.4028E+01 | -1.1524E+02 | 0 | 0 |
| 7 | -24.398 | -9.0742E-01 | 1.0296E+00 | -4.7261E-01 | 0 | 0 | 0 | 0 |
| 8 | 11.451 | 4.1631E-01 | -1.8991E+00 | 7.5847E+00 | -2.0738E+01 | 3.7869E+01 | -3.8675E+01 | 1.6961E+01 |
| 9 | -2.0144 | -3.3929E-01 | -1.2574E-01 | 1.3717E+00 | -1.9373E+00 | 9.121E-01 | 3.919E+00 | -3.6682E+00 |
| 10 | -2.2187 | -9.3793E-01 | 1.5733E+00 | -1.8471E+00 | 1.4946E+00 | -7.7896E-01 | 2.3373E-01 | -3.0512E-02 |
| 11 | -3.12 | -5.5265E-01 | 8.8762E-01 | -1.0322E+00 | 7.6568E-01 | -3.5011E-01 | 8.8585E-02 | -9.4217E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.00708 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.19 | mm | 0.114 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.16 | mm | 0.00928 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.07 | mm | 0.0166 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
