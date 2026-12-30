# Miniature camera lens, 6 elements, 4.13 mm, f/2

- lens: US10816767B2/embodiment-1
- source: US10816767B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.13
- f_number: 2
- half_field_deg: 40.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.13 mm at f/2, with a half field of
40.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.285 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.38 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.85 | 0.377 | 1.6575 / 56.3 | element 1, asphere |
| 2 | 2.376 | 0.256 | air | asphere |
| 3 | 3.998 | 0.707 | 1.7294 / 56.8 | element 2, asphere |
| 4 | 11.337 | 0.279 | air | asphere |
| 5 | -1243.219 | 0.199 | 1.6456 / 21 | element 3, asphere |
| 6 | -1243.297 | 0.218 | air | asphere |
| 7 | -2.978 | 0.519 | 1.53 / 54.38 | element 4, asphere |
| 8 | -1.47 | 0.047 | air | asphere |
| 9 | -1.496 | 0.265 | 1.614 / 25.6 | element 5, asphere |
| 10 | -5.388 | 0.177 | air | asphere |
| 11 | 1.507 | 0.981 | 1.6047 / 39.16 | element 6, asphere |
| 12 | 1.647 | 0.646 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.46542 | -0.014581204 | 0.008705034 | -0.014847249 | 0.012612933 | -0.008804664 | 0.003559367 | -8.92226E-04 |
| 2 | 0.71056 | -0.014111299 | -0.005245909 | 0.004047902 | -0.002590863 | -0.012375923 | 0.007638762 | -0.001426917 |
| 3 | -22.609 | 0.020556793 | -0.035976439 | -0.001687134 | 0.038770133 | -0.0667713 | 0.032548795 | -0.003662288 |
| 4 | 17.99 | -0.043934514 | -0.022200911 | -0.035502047 | 0.060207325 | -0.064609731 | 0.027661633 | -0.002145938 |
| 5 | -1.5114E+20 | -0.09248646 | -0.045574161 | -0.053762377 | -0.005138911 | 0.027081161 | 0.003309304 | -0.002710886 |
| 6 | -6.2199E+10 | -0.050948956 | 0.044212234 | -0.14160336 | 0.15183189 | -0.087921452 | 0.021313673 | 4.08464E-05 |
| 7 | 3.5092 | -0.036141487 | 0.048148728 | 0.06881162 | -0.057618975 | -0.012950533 | 0.020739406 | -0.003853004 |
| 8 | -0.31029 | 0.00490344 | -0.036033887 | 0.063556598 | -0.036332377 | 0.018238846 | -0.003032461 | -1.35787E-04 |
| 9 | -8.5482 | 0.002948325 | -0.18630786 | 0.36302583 | -0.43038263 | 0.30137763 | -0.11143538 | 0.01654098 |
| 10 | -9.2853 | -0.1613754 | 0.24075179 | -0.25740409 | 0.1711458 | -0.063895743 | 0.0124 | -9.73E-04 |
| 11 | -10.194 | -0.1613754 | 0.029497136 | -0.002194327 | -2.15317E-04 | 1.01E-05 | 6.85E-06 | -6.53E-07 |
| 12 | -4.4395 | -0.10569182 | 0.016605359 | -0.002939752 | 3.0622E-04 | -1.69E-05 | 4.81E-07 | -1.25E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.13 | mm | 0.0165 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful: A4 of surface 11.** The patent prints the same A4 for surfaces 10 and 11 (-0.1613754),
  so one of the two was probably copied by mistake. With the printed numbers rays off the axis do
  not meet in a sharp point. The other lenses of this applicant from the same time have the same
  fault. The number is as printed.
