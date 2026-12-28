# Miniature camera lens, 5 elements, 1.8 mm, f/2.6

- lens: US8605367B2/table-7
- source: US8605367B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 2.6
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for imaging
pickup". It has 5 elements and 10 aspheric surfaces. The focal length is 1.8 mm at f/2.6, with a
half field of 35.2 degrees.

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
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.06 | air | stop |
| 2 | 0.83498 | 0.335 | 1.544 / 55.9 | element 1, asphere |
| 3 | -21.3507 | 0.07 | air | asphere |
| 4 | -5.9271 | 0.22 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.80412 | 0.1 | air | asphere |
| 6 | 3.7837 | 0.298 | 1.544 / 55.9 | element 3, asphere |
| 7 | -18.615 | 0.077 | air | asphere |
| 8 | -2.68887 | 0.33 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.46256 | 0.075 | air | asphere |
| 10 | -6.3618 | 0.245 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.47155 | 0.3 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.2 |  |
| 13 | infinity | 0.138 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.527995 | 1.47359E-01 | -4.64638E-01 | 6.25308E+00 | -4.71791E+01 | 6.41626E-09 | 0 | 0 |
| 3 | -1 | -2.84796E-01 | -5.93503E+00 | 2.06027E+01 | -1.12665E+02 | -1.91662E-07 | 0 | 0 |
| 4 | -90 | -8.14549E-01 | -4.31496E+00 | -3.75E+00 | 3.27216E+01 | -1.91575E+02 | 0 | 0 |
| 5 | 9.09022 | -4.04063E-01 | -1.47071E+00 | 2.96331E+00 | -7.90518E+00 | -8.58307E-07 | 0 | 0 |
| 6 | -50.5883 | -1.52834E-01 | -1.76867E+00 | 3.85827E+00 | 3.78816E+00 | -6.39031E+01 | 0 | 0 |
| 7 | 1 | -2.15637E-01 | -1.29295E+00 | -5.21609E+00 | -4.71082E+00 | 3.18331E+01 | 0 | 0 |
| 8 | 17.7871 | 2.14096E-01 | -6.82614E-01 | 3.92507E+01 | -3.96045E+02 | 1.70329E+03 | -3.72966E+03 | 3.28928E+03 |
| 9 | -3.31996 | -4.38731E-01 | 8.16921E-01 | 1.79339E+01 | -4.63389E+01 | -3.035E+01 | 1.79816E+02 | -1.34425E+02 |
| 10 | -90 | -2.0402E+00 | 7.44776E+00 | -1.8311E+01 | 2.80099E+01 | -2.70918E+01 | 1.60342E+01 | -4.01492E+00 |
| 11 | -5.87567 | -1.18656E+00 | 3.67354E+00 | -8.53587E+00 | 1.28293E+01 | -1.2158E+01 | 6.43635E+00 | -1.43141E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.16 | mm | 0.0173 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.81 | mm | 0.0465 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.98 | mm | 0.00784 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.81 | mm | 0.00648 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
