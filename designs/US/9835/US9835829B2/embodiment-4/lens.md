# Wide-angle lens, 5 elements, 0.854 mm, f/1.8

- lens: US9835829B2/embodiment-4
- source: US9835829B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.854
- f_number: 1.8
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 9 aspheric surfaces. The focal length is 0.854 mm at f/1.8,
with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.0032 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.69581 | 8 | 1.565 / 58 | element 1, conic |
| 2 | 4.3543 | 17.07889 | air | asphere |
| 3 | 49.68607 | 1.425896 | 1.565 / 58 | element 2, asphere |
| 4 | 8.07054 | 12.41534 | air | asphere |
| 5 | infinity | -0.33949 | air | stop |
| 6 | 3.37181 | 1.957908 | 1.565 / 58 | element 3, asphere |
| 7 | -5.09692 | 0.841654 | air | asphere |
| 8 | -11.6907 | 0.402838 | 1.65 / 21.4 | element 4, asphere |
| 9 | 2.55551 | 0.113596 | air | asphere |
| 10 | 4.51333 | 1.251703 | 1.565 / 58 | element 5, asphere |
| 11 | -3.67781 | 0.8 | air | asphere |
| 12 | infinity | 0.85 | 1.517 / 64.13 |  |
| 13 | infinity | 1.597782 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.440261 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.882584 | -2.42256E-04 | 4.64768E-06 | 4.19833E-09 | 2.40979E-14 | -7.06167E-13 | -8.98687E-15 |
| 3 | 15.474721 | 3.88845E-06 | -1.05379E-06 | -3.90435E-10 | -1.01661E-11 | 1.79656E-12 | -1.23863E-14 |
| 4 | 1.329643 | 1.92207E-04 | -6.11009E-06 | 1.42111E-06 | -1.7865E-08 | 4.24081E-20 | -7.48428E-21 |
| 6 | -1.777957 | 4.06841E-03 | -6.79747E-04 | 1.97809E-04 | -5.44745E-05 | -1.78608E-19 | 4.70503E-23 |
| 7 | 2.84218 | 1.4342E-02 | -3.36527E-03 | 6.43266E-04 | -8.50804E-05 | -5.82874E-19 | 2.45073E-21 |
| 8 | 29.118433 | -2.15386E-02 | 3.13942E-03 | 5.66152E-04 | -1.58101E-04 | -1.58113E-18 | 3.6732E-20 |
| 9 | -4.78026 | -5.30632E-03 | 4.56969E-04 | 3.87991E-04 | -6.66387E-05 | 6.71158E-20 | 2.3416E-20 |
| 10 | 1.642938 | -3.20956E-04 | -6.60907E-04 | 1.77597E-04 | -8.89048E-06 | 2.17312E-19 | -5.61147E-20 |
| 11 | -0.452729 | 6.98376E-03 | 2.50386E-03 | 8.07165E-05 | 2.31349E-06 | 2.15148E-18 | 1.28473E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.8537 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.80866 | mm | 0.0705 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.2141 | mm | 0.138 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.90723 | mm | 0.0313 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.16409 | mm | 0.0253 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.78464 | mm | 0.0303 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
- **Doubtful value** `f_element4` (calculated -3.19076): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
