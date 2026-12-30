# Zoom lens, 7 elements, 29.72 to 84.39 mm, f/4.6 to 10.14

- lens: US6008953A/example-5
- source: US6008953A
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.72 to 84.39
- f_number: 4.6 to 10.14
- half_field_deg: 36.05 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 29.72 to 84.39 mm at f/4.6 to 10.14, with a half field of 36.05 to
14.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d14 |
|---|---|---|---|---|---|
| 1 | 29.72 | 4.6 | 36.05 | 12.68 | 7.513099 |
| 2 | 60.04 | not given | not given | 4.23 | 38.392889 |
| 3 | 84.39 | 10.14 | 14.4 | 1.84 | 63.235181 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.72 | 1.74 | 1.620041 / 36.3 | element 1 |
| 2 | -19.387 | 0.13 | air |  |
| 3 | -17.75 | 1.25 | 1.72782 / 40.6 | element 2 |
| 4 | 587.339 | 0.45 | air | asphere |
| 5 | -334.722 | 4.51 | 1.48749 / 70.2 | element 3 |
| 6 | -10.527 | 1.25 | 1.785896 / 44.2 | element 4 |
| 7 | -15.087 | 1.16 | air |  |
| 8 | -72.901 | 2.96 | 1.48749 / 70.2 | element 5 |
| 9 | -11.161 | 0.75 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -57.783 | 3.08 | 1.72782 / 40.6 | element 6 |
| 12 | -24.019 | 4.05 | air | asphere |
| 13 | -10.743 | 2.13 | 1.804 / 49.6 | element 7 |
| 14 | -100.693 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -39.7102 | 1.83193E-04 | 1.77523E-06 | -7.15102E-09 | 7.62065E-10 |
| 12 | 4.32094 | -1.39729E-05 | 4.95615E-08 | -3.51679E-09 | 3.00982E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.72 | mm | 0.119 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 60.04 | mm | 0.24 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 84.39 | mm | 0.338 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
