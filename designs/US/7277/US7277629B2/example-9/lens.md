# Zoom lens, 13 elements, 5.847 to 29.235 mm, f/2.8 to 3.69

- lens: US7277629B2/example-9
- source: US7277629B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.847 to 29.235
- f_number: 2.8 to 3.69
- half_field_deg: 38.49 to 9.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera apparatus and portable
information terminal apparatus". It has 13 elements and 3 aspheric surfaces. The focal length is
5.847 to 29.235 mm at f/2.8 to 3.69, with a half field of 38.49 to 9.04 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.847 | 2.797 | 38.49 | 1 | 19.676 | 7.347 | 1.419 | 2.037 | 0.989373 |
| 2 | 12.979 | not given | not given | 10.426 | 10.27 | 2.732 | 5.671 | 2.385 | 0.988544 |
| 3 | 29.235 | 3.685 | 9.04 | 19.656 | 1 | 1.04 | 4.167 | 5.592 | 0.988746 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.295 | 2 | 1.75677 / 32.3 | element 1 |
| 2 | 32.4 | 3.617 | 1.487 / 70.4 | element 2 |
| 3 | 90.213 | 0.1 | air |  |
| 4 | 21.604 | 5.493 | 1.57081 / 63.2 | element 3, asphere |
| 5 | -191.613 | d5 | air |  |
| 6 | -117.926 | 0.8 | 1.80386 / 37 | element 4, asphere |
| 7 | 8.531 | 4.472 | air |  |
| 8 | -15.502 | 0.8 | 1.487 / 70.4 | element 5 |
| 9 | 18.007 | 2.36 | 1.847 / 23.8 | element 6 |
| 10 | -78.902 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 10.432 | 0.04 | 1.5194 / 52.1 | element 7, asphere |
| 13 | 9.434 | 1.227 | 1.54292 / 65.2 | element 8 |
| 14 | 16.887 | d14 | air |  |
| 15 | 22.01 | 6.817 | 1.487 / 70.4 | element 9 |
| 16 | -18.362 | 0.1 | air |  |
| 17 | 23.596 | 1.41 | 1.69304 / 54.1 | element 10 |
| 18 | 184.808 | 0.1 | air |  |
| 19 | 11.785 | 2.577 | 1.487 / 70.4 | element 11 |
| 20 | -14.867 | 4.109 | 1.84191 / 29.3 | element 12 |
| 21 | 8.572 | d21 | air |  |
| 22 | 10.3 | 3.292 | 1.74803 / 50.8 | element 13 |
| 23 | 29.834 | d23 | air |  |
| 24 | infinity | 0.927 | 1.54892 / 69.3 |  |
| 25 | infinity | 0.8 | air |  |
| 26 | infinity | 0.5 | 1.5 / 64 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.19853 | -6.52478E-06 | -7.50313E-09 | -3.47208E-11 | 4.04015E-14 |
| 6 | 62.83109 | 1.1562E-04 | -8.97499E-07 | 6.63622E-09 | -2.86861E-11 |
| 12 | -2.48628 | 1.44484E-04 | -6.75823E-07 | 4.55433E-09 | -7.16329E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.847 | mm | 0.0234 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 12.979 | mm | 0.0519 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 29.235 | mm | 0.117 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
