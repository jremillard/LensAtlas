# Zoom lens, 8 elements, 5.06 to 24.29 mm, f/3.11 to 5.05

- lens: US7477457B2/example-19
- source: US7477457B2
- example: Example 19, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.11 to 5.05
- half_field_deg: 40.805 to 9.175
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 8 elements and 8 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.11 to 5.05, with a half field of 40.805 to 9.175 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.11 | 40.805 | 0.72 | 11.25 | 2.79 | 2.84 |
| 2 | 11.98 | 4.53 | 18.065 | 4.72 | 4.14 | 7.94 | 2.99 |
| 3 | 24.29 | 5.05 | 9.175 | 12.77 | 0.96 | 9.79 | 3.34 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.057 | 3.36 | 1.43875 / 94.93 | element 1, asphere |
| 2 | 16740.605 | d2 | air | asphere |
| 3 | -109.482 | 0.82 | 1.883 / 40.76 | element 2, asphere |
| 4 | 5.865 | 2.48 | air | asphere |
| 5 | 29.434 | 2.25 | 1.94595 / 17.98 | element 3 |
| 6 | -21.699 | 0.26 | air |  |
| 7 | -15.455 | 0.7 | 1.883 / 40.76 | element 4 |
| 8 | 61494.611 | d8 | air | asphere |
| 9 | infinity | 0.1 | air | stop |
| 10 | 5.519 | 2.7 | 1.58913 / 61.14 | element 5, asphere |
| 11 | -12.178 | 0.1 | air | asphere |
| 12 | 4.874 | 1.36 | 1.59201 / 67.02 | element 6 |
| 13 | 9.784 | 0.8 | 2.0017 / 20.64 | element 7 |
| 14 | 3.227 | d14 | air |  |
| 15 | -455.052 | 2.04 | 2.0017 / 20.64 | element 8, asphere |
| 16 | -15.796 | d16 | air |  |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -9.36696E-21 | -2.82322E-07 | -3.32314E-09 | 9.80939E-11 |
| 2 | 0 | 2.03046E-05 | -8.63339E-07 | 1.39119E-08 | -2.72606E-11 |
| 3 | 0 | 1.45879E-04 | -7.06884E-06 | 1.23121E-07 | -5.62979E-10 |
| 4 | 0 | -5.29316E-05 | 3.56817E-06 | -1.11723E-06 | 1.49013E-08 |
| 8 | -3.68 | -2.43119E-04 | 1.50423E-06 | -8.73464E-08 | 2.80319E-09 |
| 10 | 0 | -7.7723E-04 | 1.47499E-05 | -1.23145E-06 | 1.55776E-07 |
| 11 | 0 | 6.35918E-04 | 3.49158E-05 | -2.9152E-06 | 2.80196E-07 |
| 15 | 0 | 4.02871E-05 | 1.18379E-05 | -4.0896E-07 | 5.70846E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 19 in text.md |
| f_2 | focal length | position 2 | 11.98 | mm | 0.0479 | printed | lens table of Example 19 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
