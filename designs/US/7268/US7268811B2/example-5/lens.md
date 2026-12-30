# Zoom lens, 10 elements, 28.9 to 101.35 mm, f/3.9 to 5.85

- lens: US7268811B2/example-5
- source: US7268811B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 101.35
- f_number: 3.9 to 5.85
- half_field_deg: 36.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 10 elements and 2
aspheric surfaces. The focal length is 28.9 to 101.35 mm at f/3.9 to 5.85, with a half field of 36.8
to 12.05 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.9 | 36.8 | 3.19 | 19.66 | 7.33 | 0.59 | 38.351386 |
| 2 | 50.03 | not given | not given | 13.49 | 9.96 | 3.57 | 12.07 | 38.342912 |
| 3 | 101.35 | 5.85 | 12.05 | 35.16 | 2.74 | 0.58 | 23.81 | 38.337778 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.941 | 7.43 | 1.696797 / 55.5 | element 1 |
| 2 | -166.114 | 1.8 | 1.84666 / 23.9 | element 2 |
| 3 | 436.908 | d3 | air |  |
| 4 | 183.345 | 1.4 | 1.743198 / 49.3 | element 3 |
| 5 | 14.866 | 5.68 | air |  |
| 6 | -57.304 | 1.1 | 1.712995 / 53.9 | element 4 |
| 7 | 30.17 | 0.12 | air |  |
| 8 | 24.075 | 3.39 | 1.84666 / 23.9 | element 5 |
| 9 | 479.14 | d9 | air |  |
| 10 | infinity | 0.4 | air | stop |
| 11 | 35.55 | 2.42 | 1.696797 / 55.5 | element 6 |
| 12 | -58.869 | 0.41 | air |  |
| 13 | -33.069 | 1 | 1.84666 / 23.9 | element 7 |
| 14 | -243.194 | d14 | air |  |
| 15 | 18.423 | 3.74 | 1.48749 / 70.2 | element 8 |
| 16 | -63.379 | 9.49 | air |  |
| 17 | -29.726 | 1.8 | 1.58306 / 30.2 | element 9 |
| 18 | -50.337 | d18 | air | asphere |
| 19 | -259.166 | 1.5 | 1.49171 / 57.4 | element 10 |
| 20 | 428.319 | d20 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -2.17667 | 6.08145E-05 | 2.914E-07 | 7.21778E-10 | -6.40744E-12 |
| 20 | -1408.41 | 3.34051E-06 | -1.14059E-08 | 3.97146E-12 | 3.81791E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 50.03 | mm | 0.2 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 101.35 | mm | 0.405 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
