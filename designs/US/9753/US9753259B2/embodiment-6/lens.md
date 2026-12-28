# Wide-angle lens, 6 elements, 2.444 mm, f/2

- lens: US9753259B2/embodiment-6
- source: US9753259B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.444
- f_number: 2
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 6 elements and 6 aspheric surfaces. The focal length is 2.444 mm at f/2,
with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.73725 | 1.769099 | 1.497 / 81.61 | element 1 |
| 2 | 9.30979 | 1.213527 | air |  |
| 3 | 11.28133 | 2.000545 | 1.565 / 58 | element 2, asphere |
| 4 | 2.44067 | 3.539669 | air | asphere |
| 5 | 8.99034 | 8.952897 | 2.00272 / 19.32 | element 3 |
| 6 | 5.81026 | 0.853199 | air |  |
| 7 | infinity | 0.05 | air | stop |
| 8 | 7.48448 | 2.086861 | 1.565 / 58 | element 4, asphere |
| 9 | -5.57661 | 0.412171 | air | asphere |
| 10 | 5.29685 | 1.962138 | 1.497 / 81.61 | element 5 |
| 11 | -12.5586 | 2.295313 | air |  |
| 12 | -45.7341 | 3.48915 | 1.65 / 21.4 | element 6, asphere |
| 13 | -7.93795 | 0.5 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.025399 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.878141 | 4.60534E-04 | -7.14692E-06 | -7.24993E-08 | 4.04555E-10 |
| 4 | -0.744684 | 8.6387E-04 | -1.1438E-05 | 2.81209E-06 | -5.15683E-07 |
| 8 | 11.901861 | -6.39244E-03 | -6.5314E-04 | -1.88084E-05 | -4.19272E-05 |
| 9 | -1.175121 | -2.0682E-03 | -1.82876E-04 | 6.72122E-06 | -4.91052E-06 |
| 12 | 50 | -6.20415E-03 | -4.61478E-04 | 3.45645E-06 | -4.3286E-06 |
| 13 | -15.401579 | -5.73797E-04 | -8.18676E-05 | -4.06629E-07 | 5.29741E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.444 | mm | 0.00978 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -22.0634 | mm | 0.177 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.98497 | mm | 0.0479 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 39.015 | mm | 0.312 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.98404 | mm | 0.0479 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.76287 | mm | 0.0621 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.1376 | mm | 0.113 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 39.9974), `f_element6` (calculated 14.2585): element
  of n=1.65 or 2.00 gives a focal length about 0.6-2% longer than printed, consistently; the printed
  value fits an index at 555 nm, not the listed one.
