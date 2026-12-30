# Wide-angle lens, 9 elements, 6.165 mm, f/1.2

- lens: US10353183B2/table-5
- source: US10353183B2
- example: Table 5, in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.165
- f_number: 1.2
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical image
capturing system". It has 9 elements and 16 aspheric surfaces. The focal length is 6.165 mm at
f/1.2, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: -0.664 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.9999 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.81314607 | 7.995 | 1.565 / 58 | element 1, asphere |
| 2 | 6.284050813 | 20.021 | air | asphere |
| 3 | infinity | -1.328 | air |  |
| 4 | 12.99154508 | 4.937 | 1.565 / 54.5 | element 2, asphere |
| 5 | -14.44355481 | 2.003 | air | asphere |
| 6 | 23.52813799 | 3.515 | 1.543 / 56.5 | element 3, asphere |
| 7 | -32.99833585 | 0.386 | air | asphere |
| 8 | -50.57829115 | 1.874 | 1.661 / 20.4 | element 4, asphere |
| 9 | 6.65502044 | 0.304 | air | asphere |
| 10 | 9.990243724 | 2.438 | 1.565 / 58 | element 5, asphere |
| 11 | -1429.027789 | 0.05 | air | asphere |
| 12 | 12.71223434 | 2.349 | 1.565 / 58 | element 6, asphere |
| 13 | 18.57368315 | 2.245 | air | asphere |
| 14 | -5.41231417 | 0.748 | 1.565 / 58 | element 7, asphere |
| 15 | -4.044623666 | 0.05 | air | asphere |
| 16 | 3.980510886 | 0.896 | 1.661 / 20.4 | element 8, asphere |
| 17 | 3.396424336 | 1 | air | asphere |
| 18 | infinity | 0.2 | 1.517 / 64.2 | element 9 |
| 19 | infinity | 1.884 | air |  |
| 20 | infinity | 0.014 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.370127 | 1.699406E-05 | -1.069473E-07 | 1.465769E-10 | -5.695906E-14 |
| 2 | -0.5723285 | 1.245508E-04 | 9.426423E-07 | 5.492683E-09 | 1.307686E-10 |
| 4 | -0.4300995 | -4.871245E-05 | -1.984065E-07 | -1.267792E-08 | 1.198372E-10 |
| 5 | 0.4644583 | 1.893597E-04 | -5.041696E-07 | -1.354202E-08 | 2.365872E-10 |
| 6 | -6.55154 | -1.133139E-04 | 4.541605E-06 | -6.808611E-08 | 1.041814E-09 |
| 7 | 9.035099 | -2.387423E-04 | -4.205935E-07 | 2.041335E-08 | 3.522812E-10 |
| 8 | 29.15106 | -2.386921E-04 | -6.549488E-06 | 3.567825E-08 | 1.07155E-09 |
| 9 | -0.1711866 | -8.347412E-04 | 5.094793E-06 | -9.231836E-08 | -1.433059E-09 |
| 10 | 0.8989668 | 1.414611E-04 | -9.569978E-06 | 2.012949E-07 | -4.444287E-09 |
| 11 | 50 | 6.603477E-04 | 1.266918E-05 | -4.607499E-07 | 5.721538E-10 |
| 12 | -10.60362 | -2.840374E-04 | 6.019801E-06 | 5.758939E-07 | -1.745097E-08 |
| 13 | -19.16015 | -8.231024E-04 | -1.152206E-05 | 4.484477E-07 | -6.051907E-09 |
| 14 | -25.50824 | 1.628115E-04 | -2.234133E-05 | 1.681755E-07 | 4.641E-09 |
| 15 | -6.658597 | -1.756415E-04 | 1.309262E-05 | 2.328071E-07 | -1.041996E-10 |
| 16 | -12.22669 | -1.875923E-03 | -1.205117E-05 | 9.303431E-07 | -1.977824E-08 |
| 17 | -9.226652 | -2.022724E-03 | 1.561214E-05 | -1.440317E-08 | -3.400772E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1648 | mm | 0.0247 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number was added in the second check from the text of the patent.
