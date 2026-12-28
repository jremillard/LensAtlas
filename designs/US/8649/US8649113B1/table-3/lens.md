# Miniature camera lens, 5 elements, 1.75 mm, f/2

- lens: US8649113B1/table-3
- source: US8649113B1
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.75
- f_number: 2
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.75 mm at f/2, with a half
field of 41 degrees.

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
- Half field: 41.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.726 | 0.212 | 1.65 / 21.4 | element 1, asphere |
| 2 | 1.51 | 0.126 | air | asphere |
| 3 | infinity | -0.064 | air | stop |
| 4 | 1.18 | 0.426 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.304 | 0.209 | air | asphere |
| 6 | -1.356 | 0.22 | 1.65 / 21.4 | element 3, asphere |
| 7 | -94.591 | 0.055 | air | asphere |
| 8 | -2.424 | 0.511 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.54 | 0.069 | air | asphere |
| 10 | 0.906 | 0.309 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.435 | 0.45 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.176 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.8643 | -4.513E-02 | 8.2378E-01 | -4.337E+00 | 1.316E+01 | -1.141E+01 | 0 | 0 |
| 2 | -6.0705 | 7.0237E-02 | -8.6492E-01 | 2.015E+01 | -1.0577E+02 | 2.9842E+02 | 0 | 0 |
| 4 | -4.8165 | 8.162E-02 | -1.2391E+00 | 8.6857E+00 | -7.6515E+00 | 1.8784E-05 | 0 | 0 |
| 5 | -24.982 | -9.9036E-01 | 6.0278E-01 | -1.3254E+01 | 3.8796E+01 | 1.8781E-05 | 0 | 0 |
| 6 | -8.5197 | -2.7435E+00 | 3.5328E+00 | -4.4443E+01 | 2.3948E+02 | -3.4474E+02 | 0 | 0 |
| 7 | 3 | -1.1872E+00 | 1.4593E+00 | -1.1961E+00 | 8.7514E-01 | -1.3412E-01 | 0 | 0 |
| 8 | 9.3694 | 4.2389E-01 | -2.9795E+00 | 1.5361E+01 | -5.0865E+01 | 1.1337E+02 | -1.4172E+02 | 7.6176E+01 |
| 9 | -2.0529 | -3.7868E-01 | -1.5132E-01 | 2.6632E+00 | -4.9993E+00 | 2.4968E+00 | 1.4032E+01 | -1.6051E+01 |
| 10 | -2.4077 | -1.3379E+00 | 2.6024E+00 | -3.6887E+00 | 3.6702E+00 | -2.336E+00 | 8.535E-01 | -1.3629E-01 |
| 11 | -3.1374 | -7.6768E-01 | 1.4708E+00 | -2.0664E+00 | 1.8749E+00 | -1.05E+00 | 3.2543E-01 | -4.2181E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.75 | mm | 0.007 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -30.34 | mm | 0.243 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.75 | mm | 0.014 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.12 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.16 | mm | 0.00928 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.02 | mm | 0.0162 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
