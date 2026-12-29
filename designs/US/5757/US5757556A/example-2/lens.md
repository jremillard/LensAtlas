# Zoom lens, 6 elements, 30.63 to 59 mm, f/4 to 7.71

- lens: US5757556A/example-2
- source: US5757556A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.63 to 59
- f_number: 4 to 7.71
- half_field_deg: 35.25 to 20.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 2 aspheric
surfaces. The focal length is 30.63 to 59 mm at f/4 to 7.71, with a half field of 35.25 to 20.15
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.415 behind surface 4, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 30.63 | 4 | 35.25 | 8.5 | 8.142687 |
| 2 | 43.62 | not given | not given | 3.93 | 20.963999 |
| 3 | 59 | 7.71 | 20.15 | 1.11 | 36.216326 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.5 | 1.87 | 1.48749 / 70.2 | element 1 |
| 2 | 22.81 | 0.57 | air |  |
| 3 | -109.42 | 1.5 | 1.638539 / 55.4 | element 2 |
| 4 | 68.62 | 2.83 | air | asphere |
| 5 | 75.32 | 1.37 | 1.805181 / 25.4 | element 3 |
| 6 | 21.7 | 1.5 | air |  |
| 7 | 27.26 | 3.07 | 1.622799 / 57.1 | element 4 |
| 8 | -12.78 | d8 | air |  |
| 9 | -29.86 | 2.62 | 1.647689 / 33.8 | element 5 |
| 10 | -19.36 | 4.43 | air | asphere |
| 11 | -10.23 | 1.5 | 1.719995 / 50.3 | element 6 |
| 12 | -78.02 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.423E-04 | 2.211E-06 | -1.207E-08 | 0 |
| 10 | 0 | -4.668E-05 | 5.764E-08 | -8.369E-09 | 3.325E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.63 | mm | 0.123 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 43.62 | mm | 0.174 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 59 | mm | 0.236 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts the stop between the front and the rear part of the first lens group, that is
  between surfaces 4 and 5
