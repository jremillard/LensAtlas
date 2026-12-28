# Zoom lens, 9 elements, 7.64 to 8.49 mm, f/2.77 to 2.88

- lens: US10895709B2/example-2
- source: US10895709B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.64 to 8.49
- f_number: 2.77 to 2.88
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Lens apparatus and image capturing apparatus
including the same". It has 9 elements and 4 aspheric surfaces. The focal length is 7.64 to 8.49 mm
at f/2.77 to 2.88, with a half field of 90 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 7.64 | 2.77 | 90 | 7.03 | 45.19 | 0.16 | 19.48 |
| 2 | 8.49 | 2.88 | 90 | 24.1 | 11.66 | 6.25 | 15.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.714 | 2 | 1.48749 / 70.2 | element 1 |
| 2 | 33.585 | 10.54 | air |  |
| 3 | 53.406 | 1.5 | 1.67529 / 59.3 | element 2 |
| 4 | 24.11 | 19.01 | air |  |
| 5 | -50.122 | 1.5 | 1.43875 / 94.7 | element 3 |
| 6 | 22.866 | 6.75 | air |  |
| 7 | 65.611 | 3.79 | 1.77104 / 49.6 | element 4 |
| 8 | 191.883 | d8 | air | asphere |
| 9 | -44.898 | 7.41 | 1.43875 / 94.7 | element 5 |
| 10 | -29.515 | d10 | air | asphere |
| 11 | infinity | 0.5 | air | stop |
| 12 | 19.205 | 2.4 | 1.6223 / 64.7 | element 6, asphere |
| 13 | 178.006 | 13.08 | air |  |
| 14 | 27.239 | 1.6 | 1.89246 / 28.4 | element 7 |
| 15 | 11.257 | 5.07 | 1.43875 / 94.7 | element 8 |
| 16 | -586.919 | d16 | air |  |
| 17 | 28.11 | 3 | 1.55332 / 71.7 | element 9 |
| 18 | 118.344 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 100.496 | -4.72863E-06 | -9.63841E-09 | 2.20544E-11 | -5.91022E-14 | 0 |
| 10 | 0.946797 | 4.57154E-06 | 5.29316E-09 | -4.67089E-12 | 6.43843E-14 | -5.45576E-17 |
| 12 | 0 | -1.19114E-05 | -1.4366E-09 | -2.68917E-10 | 0 | 0 |
| 18 | 0 | 3.65423E-06 | -3.001E-08 | -6.18983E-10 | 1.45808E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.64 | mm | 0.0306 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 19.48 | mm | 0.0779 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 8.49 | mm | 0.034 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.45 | mm | 0.0618 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
