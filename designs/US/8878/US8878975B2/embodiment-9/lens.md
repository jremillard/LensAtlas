# Miniature camera lens, 4 elements, 1.85 mm, f/2.4

- lens: US8878975B2/embodiment-9
- source: US8878975B2
- example: Embodiment 9, TABLE-US-00032 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.85
- f_number: 2.4
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image optical lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 1.85 mm at f/2.4, with a half field
of 34.5 degrees.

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
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.085 | air | stop |
| 2 | 0.74571 | 0.367 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.0974 | 0.102 | air | asphere |
| 4 | 28.5714 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.76459 | 0.105 | air | asphere |
| 6 | -3.0821 | 0.391 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.43266 | 0.03 | air | asphere |
| 8 | 14.8148 | 0.241 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.45674 | 0.3 | air | asphere |
| 10 | infinity | 0.15 | 1.517 / 64.2 |  |
| 11 | infinity | 0.344 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.462928 | 6.96321E-02 | -3.66977E-01 | 4.90285E+00 | -3.30507E+01 | 0 | 0 | 0 |
| 3 | -1.50562 | -1.10927E+00 | -2.97696E+00 | -1.32052E+01 | 4.13444E+01 | 0 | 0 | 0 |
| 4 | -1 | -2.09065E+00 | -4.03232E+00 | -2.70633E+01 | 4.03291E+02 | -8.82246E+02 | 0 | 0 |
| 5 | -8.45028 | -4.80904E-01 | -3.23076E+00 | 7.94006E+00 | 4.6777E+01 | 0 | 0 | 0 |
| 6 | -4.07248 | 1.33094E+00 | -5.52155E+00 | 3.67291E+01 | -3.39866E+02 | 1.60354E+03 | -3.80036E+03 | 3.50937E+03 |
| 7 | -4.35399 | -4.5476E-02 | 1.84934E+00 | 1.0739E+01 | -4.61926E+01 | -1.17408E+01 | 2.09763E+02 | -2.10895E+02 |
| 8 | -1 | -1.05472E+00 | 2.34431E+00 | -3.91115E+00 | 6.69501E+00 | -6.97987E+00 | 4.18551E+00 | -1.68989E+00 |
| 9 | -7.08107 | -1.02207E+00 | 2.87904E+00 | -6.60847E+00 | 1.01685E+01 | -9.97783E+00 | 5.65782E+00 | -1.37835E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.85 | mm | 0.0074 | printed | TABLE-US-00032 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.94 | mm | 0.0155 | printed | TABLE-US-00032 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.8 | mm | 0.051 | printed | TABLE-US-00032 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.88 | mm | 0.00704 | printed | TABLE-US-00032 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.87 | mm | 0.00696 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
