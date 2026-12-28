# Wide-angle lens, 5 elements, 2.493 mm, f/1.8

- lens: US10139602B2/embodiment-4
- source: US10139602B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.493
- f_number: 1.8
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system for electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.493 mm at f/1.8, with a half field of 70 degrees.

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
- Half field: 69.9993 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.55153559 | 1.739 | 1.564 / 60.67 | element 1, asphere |
| 2 | 4.851306775 | 7.206 | air | asphere |
| 3 | -9.600820766 | 13.068 | 2.001 / 29.13 | element 2, asphere |
| 4 | -12.44939608 | 7.301 | air | asphere |
| 5 | infinity | 2.403 | air | stop |
| 6 | 9.252496997 | 7.668 | 1.538 / 74.7 | element 3, asphere |
| 7 | -4.303454839 | 0.05 | air | asphere |
| 8 | -5.321707354 | 0.525 | 2.003 / 19.32 | element 4, asphere |
| 9 | -21.49281465 | 2.72 | air | asphere |
| 10 | 6.913583693 | 5.063 | 1.801 / 34.97 | element 5, asphere |
| 11 | -99.95565768 | 0.6 | air | asphere |
| 12 | infinity | 0.5 | 1.517 / 64.13 |  |
| 13 | infinity | 1.159 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 4.336741 | 2.42582E-05 | -1.263797E-07 | -1.058738E-09 | 5.669801E-12 |
| 2 | -0.4489416 | -2.58847E-04 | -1.586017E-05 | 4.948404E-07 | -9.582254E-09 |
| 3 | -0.2509734 | 6.916502E-05 | 7.092296E-06 | -1.084805E-07 | 2.568878E-10 |
| 4 | -1.015818 | 6.19991E-05 | 1.200966E-07 | -1.367562E-08 | 8.859395E-11 |
| 6 | 0.7538384 | 1.057352E-04 | -1.717556E-05 | 8.998194E-07 | -7.156188E-08 |
| 7 | -0.5444393 | 2.522186E-03 | -4.296169E-05 | -2.101302E-06 | 9.208966E-08 |
| 8 | -1.572064 | 9.01641E-04 | 4.745843E-05 | -4.080696E-06 | -3.415357E-08 |
| 9 | -31.20855 | 4.743357E-04 | 5.849748E-05 | 1.445734E-07 | -1.190223E-07 |
| 10 | 0.08895273 | -3.981542E-04 | 4.908479E-06 | -4.101328E-08 | -5.201461E-10 |
| 11 | -2.405054 | 1.54E-03 | -4.004867E-05 | -6.716699E-07 | 6.442725E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4925 | mm | 0.00997 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.918 | mm | 0.0793 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 31.998 | mm | 0.256 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.795 | mm | 0.0544 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.105 | mm | 0.0568 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.205 | mm | 0.0656 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element2` (calculated 32.3706), `f_element4` (calculated -7.16839): printed
  focal lengths are computed at the 555 nm reference wavelength; the table's high-dispersion index
  is a d-line value.
