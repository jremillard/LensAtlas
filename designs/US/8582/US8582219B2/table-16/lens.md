# Miniature camera lens, 3 elements, 1.26 mm, f/2.9

- lens: US8582219B2/table-16
- source: US8582219B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.26
- f_number: 2.9
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
capture". It has 3 elements and 6 aspheric surfaces. The focal length is 1.26 mm at f/2.9, with a
half field of 31.2 degrees.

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
- Half field: 31.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air | stop |
| 2 | -58.4112 | 0.482 | 1.543 / 56.5 | element 1, asphere |
| 3 | -0.46491 | 0.284 | air | asphere |
| 4 | -0.27646 | 0.25 | 1.632 / 23.4 | element 2, asphere |
| 5 | -0.89961 | 0.238 | air | asphere |
| 6 | 0.50997 | 0.48 | 1.543 / 56.5 | element 3, asphere |
| 7 | 2.66414 | 0.14 | air | asphere |
| 8 | infinity | 0.4 | 1.517 / 64.2 |  |
| 9 | infinity | 0.115 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -100 | -1.27147E+00 | -3.16407E+01 | 8.42506E+02 | 2.16702E+03 | -5.20566E+05 | 5.76484E+06 | 0 |
| 3 | 0 | 5.81339E-01 | 1.08527E+00 | 7.428E+01 | -7.38572E+02 | 2.25567E+03 | 5.58171E+01 | 0 |
| 4 | -0.800726 | 2.26656E+00 | 2.37377E+01 | 1.00362E+01 | -8.73665E+02 | 1.21597E+03 | 1.44217E+04 | -3.82036E+04 |
| 5 | 1.52392 | -3.26781E+00 | 4.09856E+01 | -2.32916E+02 | 7.70456E+02 | -4.51645E+02 | -4.27814E+03 | 8.60071E+03 |
| 6 | -3.68801 | -5.94567E-01 | 4.52275E+00 | -1.4606E+01 | 1.86838E+01 | -8.77288E+00 | 0 | 0 |
| 7 | 4.32393 | -1.30133E-01 | 1.93023E+00 | -6.4513E+00 | -1.20764E+00 | 2.28998E+01 | -2.82976E+01 | 1.10873E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.26 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.86 | mm | 0.00688 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -0.75 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.08 | mm | 0.00864 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
