# Camera lens, 8 elements, 7.956 mm, f/1.64

- lens: US12724242B2/table-9
- source: US12724242B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.956
- f_number: 1.64
- half_field_deg: 36.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAG OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has 8
elements and 4 aspheric surfaces. The focal length is 7.956 mm at f/1.64, with a half field of 36.44
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 7.143 behind surface 5, as printed in the patent. The patent counts it from the front of the
  first lens: 12.898 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -12.898 | air | printed place of the stop |
| 2 | 66.981 | 1.3 | 1.5891 / 61.25 | 1 in the patent, element 1 |
| 3 | 6.97 | 3.14 | air | 2 in the patent |
| 4 | 10.852 | 1.315 | 1.7552 / 27.55 | 3 in the patent, element 2 |
| 5 | 12.189 | 6.754 | air | 4 in the patent |
| 6 | 14.845 | 5.141 | 1.6192 / 63.85 | 5 in the patent, element 3, asphere |
| 7 | -13.07 | 0.2 | air | 6 in the patent, asphere |
| 8 | 17.41 | 4.928 | 1.497 / 81.59 | 7 in the patent, element 4 |
| 9 | -8.378 | 0.05 | air | 8 in the patent |
| 10 | -10.583 | 0.25 | 1.7618 / 26.61 | 9 in the patent, element 5 |
| 11 | 31.535 | 1.441 | air | 10 in the patent |
| 12 | 25.66 | 0.8 | 1.8513 / 40.1 | 11 in the patent, element 6, asphere |
| 13 | 68311.732 | 1.686 | air | 12 in the patent, asphere |
| 14 | 31.282 | 5.372 | 1.734 / 51.49 | 13 in the patent, element 7 |
| 15 | 109.687 | 1.541 | air | 14 in the patent |
| 16 | -10.854 | 0.5 | 1.8052 / 25.48 | 15 in the patent, element 8 |
| 17 | -281.556 | 0.199 | air | 16 in the patent |
| 18 | infinity | 0.9 | 1.5168 / 64.21 | 17 in the patent |
| 19 | infinity | 0.199 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 8.2388 | -4.7605E-04 | -1.5285E-05 | 6.7999E-07 | -6.7779E-08 | 2.05E-09 | -3.5635E-11 | 3.4356E-13 |
| 7 | -0.15012 | 3.0849E-05 | -2.9007E-06 | 3.7222E-07 | -2.3188E-08 | 1.0089E-09 | -4.1172E-12 | -4.4906E-13 |
| 12 | 18.275 | 9.3322E-05 | 1.3877E-05 | -5.9836E-08 | 3.1466E-11 | -2.1374E-10 | 2.2834E-12 | 7.0198E-14 |
| 13 | -90 | 4.6139E-04 | 1.6877E-05 | 1.3448E-07 | -3.5222E-09 | 1.054E-10 | -4.7993E-12 | -6.0343E-14 |

| surface | A18 | A20 |
|---|---|---|
| 6 | -1.3188E-15 | -2.2252E-15 |
| 7 | -1.7248E-14 | 9.701E-16 |
| 12 | -1.1661E-15 | -8.0521E-17 |
| 13 | 4.8322E-15 | -6.965E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.956 | mm | 0.0318 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- Corrected on 2026-12-30: the stop is 7.143 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The printed distance of 12.898 leads there, and the picture away from
  its middle is only sharp with the stop at this place, in all examples of the patent. At half to
  two thirds of the field the light spot is now 1.4 micrometers (rms radius); before, it was 445.
