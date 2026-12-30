# Zoom lens, 7 elements, 39.3 to 87.3 mm, f/4.2 to 7

- lens: US5424870A/embodiment-2
- source: US5424870A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 87.3
- f_number: 4.2 to 7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 7
elements and 10 aspheric surfaces. The focal length is 39.3 to 87.3 mm at f/4.2 to 7. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39.3 | 4.2 | not given | 1.6 | 11.017 | 10.243234 |
| 2 | 58.6 | 5.5 | not given | 5.7 | 6.536 | 22.260833 |
| 3 | 87.3 | 7 | not given | 9.4 | 2.8 | 39.022107 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -109.974 | 2.5 | 1.84666 / 23.82 | element 1 |
| 2 | -504.727 | 1.359 | air | asphere |
| 3 | 19.409 | 2.9 | 1.5168 / 64.2 | element 2, asphere |
| 4 | -115.358 | d4 | air | asphere |
| 5 | -28.745 | 3.3 | 1.80741 / 31.59 | element 3, asphere |
| 6 | 1070.583 | 4.8 | air |  |
| 7 | 49.94 | 2.801 | 1.58267 / 46.43 | element 4 |
| 8 | -15.93 | d8 | air | asphere |
| 9 | -34.555 | 1.2 | 1.64769 / 31.23 | element 5, asphere |
| 10 | -32.721 | 1.8 | air |  |
| 11 | -15.07 | 0.9 | 1.7725 / 49.77 | element 6, asphere |
| 12 | -48.445 | 2 | air | asphere |
| 13 | -17.508 | 1 | 1.7545 / 51.57 | element 7, asphere |
| 14 | -32.27 | d14 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 7.2708 | 4.1724E-05 | -4.1979E-07 | 2.5749E-09 | 0 | 0 |
| 3 | 0.8719 | 4.0494E-05 | -7.0784E-07 | -2.4891E-09 | 0 | 0 |
| 4 | 0 | -1.3628E-05 | -1.2224E-07 | -4.3104E-09 | 0 | 0 |
| 5 | 2.0305 | -2.07E-05 | -3.8983E-07 | 6.1214E-09 | 2.1E-17 | 0 |
| 8 | -2.0388 | -2.5155E-05 | 2.0881E-07 | -2.1777E-09 | -1.2116E-11 | -4.9386E-13 |
| 9 | 0 | -3.6461E-06 | -5.9309E-09 | 2.0862E-11 | 0 | 0 |
| 11 | -1.030098 | 2.8333E-05 | 1.5343E-07 | 3.5186E-09 | -1.1493E-10 | 5.3816E-13 |
| 12 | 0 | -1.6819E-05 | 5.2979E-08 | 4.2974E-10 | -9.4257E-14 | 0 |
| 13 | 0 | -3.2107E-06 | -8.2841E-09 | -1.0059E-10 | 0 | 0 |
| 14 | -14.709 | -1.8504E-05 | 2.5615E-07 | -1.2897E-10 | -1.87E-11 | 6.5682E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 58.6 | mm | 0.234 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 0.349 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The program could not tell to which surface these aspheric terms belong, so they are missing here:
  A8 = 0.25749E-8, A10 = -0.12116E-10, A12 = -0.49386E-12, A12 = 0.53816E-12, A10 = -0.18700E-10,
  A12 = 0.65682E-13.
- Misprint corrected: the radius of surface 5 is printed as 28.745 and taken as -28.745. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
- Misprint corrected: the patent prints -0.30098 x 10 for surface 11, where a sphere is 1, so K
  would be -4.0098. The same surface of Embodiment 3 has -0.30098 x 10^-1, so K is -1.030098. With
  it the picture on the axis is 5 to 25 times sharper (2 to 4 um at all positions, before 5, 19 and
  74 um).
