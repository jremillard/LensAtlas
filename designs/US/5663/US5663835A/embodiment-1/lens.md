# Zoom lens, 12 elements, 28.798 to 82.5 mm, f/3.71 to 4.9

- lens: US5663835A/embodiment-1
- source: US5663835A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.798 to 82.5
- f_number: 3.71 to 4.9
- half_field_deg: 38.65 to 14.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Inner focus zoom lens". It has 12 elements and 2
aspheric surfaces. The focal length is 28.798 to 82.5 mm at f/3.71 to 4.9, with a half field of
38.65 to 14.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.7984 | 3.71 | 38.65 | 53.2968 | 0.5 | 20.4 | 42.69745 |
| 2 | 50.0048 | not given | not given | 17.5403 | 5.7138 | 16.9199 | 52.705901 |
| 3 | 82.4996 | 4.9 | 14.25 | 1 | 12.3317 | 4.0561 | 65.893601 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.0224 | 1 | 1.80411 / 46.53 | element 1 |
| 2 | 25.8275 | 9.5991 | air |  |
| 3 | 179.6222 | 1 | 1.48749 / 70.45 | element 2, asphere |
| 4 | 32.4922 | 2.8439 | air |  |
| 5 | 34.3796 | 4.3782 | 1.86074 / 23.01 | element 3 |
| 6 | 53.2985 | d6 | air |  |
| 7 | 49.2121 | 2.8044 | 1.48749 / 70.45 | element 4 |
| 8 | 354.541 | 0.1 | air |  |
| 9 | 48.1226 | 4.2785 | 1.48749 / 70.45 | element 5 |
| 10 | -62.258 | 0.1 | air |  |
| 11 | 33.8694 | 4.5046 | 1.48749 / 70.45 | element 6 |
| 12 | -56.7505 | 1 | 1.86074 / 23.01 | element 7 |
| 13 | 257.2868 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 32.9818 | 2.282 | 1.86074 / 23.01 | element 8 |
| 16 | -371.7484 | 1 | 1.58144 / 40.75 | element 9 |
| 17 | 27.7177 | 1.3386 | air |  |
| 18 | -114.6883 | 1 | 1.80454 / 39.61 | element 10 |
| 19 | 25.2292 | d19 | air |  |
| 20 | 74.2932 | 1 | 1.86074 / 23.01 | element 11, asphere |
| 21 | 41.2352 | 7.5636 | 1.6228 / 57.03 | element 12 |
| 22 | -44.8827 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.596E-06 | 2.166E-09 | -4.935E-12 | 1.401E-14 |
| 20 | 0 | -2.644E-06 | 2.816E-09 | -1.579E-12 | -3.62E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7984 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 42.6975 | mm | 0.171 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50.0048 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.7059 | mm | 0.211 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 82.4996 | mm | 0.33 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.8936 | mm | 0.264 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprints corrected: the radius of surface 16 is printed as 371.748 and taken as -371.748 and the
  radius of surface 18 is printed as 114.688 and taken as -114.688. As printed, the focal length
  does not follow from the table. A program tried every single wrong digit, lost sign and shifted
  decimal point and pairs of them. This is the change that gives the printed focal length at every
  position and the sharpest picture.
- Corrected on 2026-12-30: the radius of surface 16 is -371.7484; LensAtlas had -371.748 before,
  because a digit was lost in reading (the minus sign is a corrected misprint, see above). Text of
  the patent.
- Corrected on 2026-12-30: the radius of surface 18 is -114.6883; LensAtlas had -114.688 before,
  because a digit was lost in reading (the minus sign is a corrected misprint, see above). Text of
  the patent.
