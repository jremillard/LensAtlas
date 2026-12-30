# Zoom lens, 8 elements, 39.54 to 84.78 mm, f/3.8 to 7.7

- lens: US5113287A/example-8
- source: US5113287A
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.54 to 84.78
- f_number: 3.8 to 7.7
- half_field_deg: 28.7 to 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens with positive power front
lens group and negative power rear lens group". It has 8 elements with spherical surfaces only. The
focal length is 39.54 to 84.78 mm at f/3.8 to 7.7, with a half field of 28.7 to 14.3 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 |
|---|---|---|---|---|---|
| 1 | 39.54 | 3.8 | 28.7 | 12.1 | 7.571695 |
| 2 | 57.64 | not given | not given | 6.09 | 24.363669 |
| 3 | 84.78 | 7.7 | 14.3 | 1.88 | 49.562689 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.16 | 2.25 | 1.58267 / 46.4 | element 1 |
| 2 | 65.3 | 1.5 | air |  |
| 3 | -18.38 | 2.31 | 1.72342 / 37.9 | element 2 |
| 4 | 25.47 | 0.31 | air |  |
| 5 | 41.86 | 4.76 | 1.51633 / 64.1 | element 3 |
| 6 | -16.8 | 0.16 | air |  |
| 7 | 64.91 | 1.96 | 1.56384 / 60.7 | element 4 |
| 8 | -30 | 1.2 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -44.66 | 2.83 | 1.62004 / 36.3 | element 5 |
| 11 | -17.18 | 2.61 | air |  |
| 12 | -15.01 | 1.1 | 1.6968 / 55.5 | element 6 |
| 13 | -94.74 | 1.22 | air |  |
| 14 | -32.14 | 1.5 | 1.60311 / 60.7 | element 7 |
| 15 | -37.74 | 1.92 | air |  |
| 16 | -20.26 | 1.3 | 1.6968 / 55.5 | element 8 |
| 17 | -49.44 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.54 | mm | 0.158 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 57.64 | mm | 0.231 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 84.78 | mm | 0.339 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 5 is printed as -41.86 and taken as 41.86. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
- Corrected on 2026-12-30: the Abbe number of surface 12 is 55.5, not 35.5. The patent prints 35.5.
  The other lenses of this patent print 55.5 for the same index. Of 1589 patents in LensAtlas with
  this index, 1489 print an Abbe number within 0.25 of 55.5. The focus for blue and red light (486
  and 656 nm) then differs by 0.67 % of the focal length instead of 1 %.
