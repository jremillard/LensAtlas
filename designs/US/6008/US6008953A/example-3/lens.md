# Zoom lens, 6 elements, 28.95 to 78 mm, f/3.62 to 9.75

- lens: US6008953A/example-3
- source: US6008953A
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.95 to 78
- f_number: 3.62 to 9.75
- half_field_deg: 36.75 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 28.95 to 78 mm at f/3.62 to 9.75, with a half field of 36.75 to 15.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 28.95 | 3.62 | 36.75 | 10.93 | 7.63314 |
| 2 | 56.91 | not given | not given | 3.47 | 36.352854 |
| 3 | 78 | 9.75 | 15.5 | 1.38 | 58.068753 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.3 | 1.5 | 1.786 / 41 | element 1 |
| 2 | -1084.93 | 0.31 | air | asphere |
| 3 | 164.15 | 4.6 | 1.575 / 41.5 | element 2 |
| 4 | -10.18 | 0.87 | 1.84665 / 23.8 | element 3 |
| 5 | -14.58 | 1.82 | air |  |
| 6 | -145.17 | 2.78 | 1.48749 / 70.2 | element 4 |
| 7 | -11.66 | 0.7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -58 | 2.8 | 1.66532 / 55.4 | element 5, asphere |
| 10 | -35.88 | 4.82 | air | asphere |
| 11 | -10.01 | 1.5 | 1.72915 / 54.7 | element 6 |
| 12 | -44.34 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -4550 | 1.736E-04 | 1.074E-06 | 1.431E-08 | 1.0321E-10 |
| 9 | 39.47 | 9.469E-05 | 9.227E-07 | -1.975E-09 | 1.524E-10 |
| 10 | 0 | 1.503E-06 | 6.886E-07 | -1.226E-08 | 1.938E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.95 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 56.91 | mm | 0.228 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected:** an image height of 0.67 mm stood here. It is the number of condition 6 of the patent,
  the focal length divided by the diagonal of the picture. The patent prints no image height.
