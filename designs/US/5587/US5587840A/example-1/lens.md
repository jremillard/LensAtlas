# Zoom lens, 7 elements, 29.04 to 101.71 mm, f/4.6 to 8.5

- lens: US5587840A/example-1
- source: US5587840A
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.04 to 101.71
- f_number: 4.6 to 8.5
- half_field_deg: 36.7 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 29.04 to 101.71 mm at f/4.6 to 8.5, with a half field of 36.7 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 29.04 | 4.6 | 36.7 | 0.5 | 3.21 | 11.39 | 6.02353 |
| 2 | 60.11 | not given | not given | 6.31 | 11.54 | 5.41 | 24.780841 |
| 3 | 101.71 | 8.5 | 12 | 12.27 | 15.71 | 2.5 | 49.151304 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.562 | 3.42 | 1.48749 / 70.2 | element 1 |
| 2 | -35.582 | 0.1 | air |  |
| 3 | -35.382 | 1.2 | 1.846659 / 23.8 | element 2 |
| 4 | -241.351 | d4 | air |  |
| 5 | 14.641 | 2.57 | 1.728249 / 28.5 | element 3 |
| 6 | 22.889 | d6 | air |  |
| 7 | infinity | 2 | air | stop |
| 8 | -10.256 | 1.02 | 1.834 / 37.2 | element 4 |
| 9 | -17.855 | 0.45 | air |  |
| 10 | 35.556 | 3.64 | 1.51633 / 64.2 | element 5 |
| 11 | -16.823 | 0.1 | air |  |
| 12 | -51.32 | 2.88 | 1.583126 / 59.4 | element 6 |
| 13 | -15.32 | d13 | air | asphere |
| 14 | -10.856 | 2 | 1.743198 / 49.3 | element 7, asphere |
| 15 | -183.856 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -3.14288 | 1.17682E-05 | 3.32391E-07 | 6.56194E-09 | -6.6357E-11 |
| 14 | -0.449468 | 1.16632E-04 | 3.72619E-07 | -4.7683E-09 | 1.97521E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.04 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 60.11 | mm | 0.24 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 101.71 | mm | 0.407 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the index of surface 3 is printed as 1.34666 and taken as 1.846659. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
- Corrected on 2026-12-30: the Abbe number of surface 5 is 28.5, not 23.5. The patent prints 23.5.
  The other lenses of this patent print 28.5 for the same index. Of 14 patents in LensAtlas with
  this index, 10 print an Abbe number within 0.25 of 28.5. The focus for blue and red light (486 and
  656 nm) then differs by 0.72 % of the focal length instead of 1.2 %.
