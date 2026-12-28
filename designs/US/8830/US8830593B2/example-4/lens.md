# Zoom lens, 8 elements, 3.19 to 7.99 mm, f/1.85 to 3.1

- lens: US8830593B2/example-4
- source: US8830593B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.19 to 7.99
- f_number: 1.85 to 3.1
- half_field_deg: 46.55 to 21.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 3.19 to 7.99 mm at f/1.85 to 3.1, with a half
field of 46.55 to 21.57 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d9 | d17 |
|---|---|---|---|---|---|---|
| 1 | 3.19 | 1.85 | 46.555 | 12.11 | 7.15 | 0 |
| 2 | 7.99 | 3.1 | 21.57 | 3.55 | 0.96 | 6.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.0647 | 0.8 | 1.7859 / 44.2 | element 1 |
| 2 | 8.787 | 3.39 | air |  |
| 3 | -12.0041 | 1.68 | 1.53389 / 56 | element 2, asphere |
| 4 | -13.2378 | 0.72 | air | asphere |
| 5 | 79.6843 | 0.7 | 1.83481 / 42.7 | element 3 |
| 6 | 6.0492 | 2.4 | air |  |
| 7 | 8.3918 | 1.57 | 1.92286 / 18.9 | element 4 |
| 8 | 12.8384 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 11.5886 | 1.5 | 1.53389 / 56 | element 5, asphere |
| 11 | 62.6674 | 0.1 | air | asphere |
| 12 | 9.3886 | 4.14 | 1.497 / 81.5 | element 6 |
| 13 | -11.4819 | 0.84 | air |  |
| 14 | 14.3873 | 0.7 | 1.92286 / 20.9 | element 7 |
| 15 | 6.0411 | 1.06 | air |  |
| 16 | 18.2998 | 2.26 | 1.51742 / 52.4 | element 8 |
| 17 | -14.571 | d17 | air |  |
| 18 | infinity | 1.01 | 1.51633 / 64.1 |  |
| 19 | infinity | 6.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.97673389E-03 | 1.87516095E-03 | -8.83901056E-05 | -3.46164616E-05 | 3.39216521E-06 | 2.83246128E-07 | -3.2523425E-08 |
| 4 | 0 | -5.14428429E-04 | 3.12292451E-03 | -3.73387017E-04 | -2.15361781E-05 | 3.59181888E-06 | 6.11999137E-07 | 2.16820702E-08 |
| 10 | 0 | 1.94128295E-03 | -1.23941301E-03 | 6.08149148E-04 | -8.51668505E-05 | -4.934626E-06 | 6.94019051E-07 | 1.80217543E-07 |
| 11 | 0 | 1.86623411E-03 | -3.36191383E-04 | 4.06331604E-04 | -2.1887643E-05 | -9.60813947E-06 | 1.17663239E-06 | -6.42807894E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.62438093E-10 | 4.02161038E-10 | -4.93251419E-11 | 0 | 0 | 0 | 0 |
| 4 | -1.2600074E-08 | -1.56205805E-09 | 2.07287653E-10 | 0 | 0 | 0 | 0 |
| 10 | 4.56975362E-09 | -4.56633408E-10 | -2.91798675E-10 | 3.76317402E-11 | -1.38781021E-11 | -2.99033991E-12 | 3.59472958E-13 |
| 11 | 6.62207183E-09 | 3.67837311E-09 | 6.28058891E-11 | -1.70699217E-10 | 3.16879777E-11 | 2.08736136E-13 | -8.60992007E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.19 | mm | 0.0128 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 7.99 | mm | 0.032 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
