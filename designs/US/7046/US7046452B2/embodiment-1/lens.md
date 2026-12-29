# Zoom lens, 6 elements, 7.5 to 27.5 mm, f/2.9 to 6

- lens: US7046452B2/embodiment-1
- source: US7046452B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 27.5
- f_number: 2.9 to 6
- half_field_deg: 34.45 to 9.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Three-group zoom lens". It has 6 elements and 6
aspheric surfaces. The focal length is 7.5 to 27.5 mm at f/2.9 to 6, with a half field of 34.45 to
9.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.9 | 34.45 | 23.36 | 8.21 | 4.59 | 0.014122 |
| 2 | 14.3 | not given | not given | 9.27 | 13.48 | 6.3 | 0.01965 |
| 3 | 27.5 | 6 | 9.9 | 3.03 | 29.21 | 3.66 | 0.034411 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.7414 | 1.3 | 1.80348 / 40.4 | element 1, asphere |
| 2 | 7.0001 | 3.02 | air | asphere |
| 3 | 11.8143 | 2.05 | 1.92286 / 20.9 | element 2 |
| 4 | 21.5413 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 7.1369 | 4.51 | 1.58913 / 61.2 | element 3 |
| 7 | -14.1 | 0.55 | 1.84666 / 23.8 | element 4 |
| 8 | -63.918 | 1.75 | air |  |
| 9 | 10.7864 | 1.05 | 1.68458 / 30.9 | element 5, asphere |
| 10 | 7.4718 | d10 | air | asphere |
| 11 | 30.0271 | 1.64 | 1.56865 / 58.6 | element 6, asphere |
| 12 | -219.3569 | d12 | air | asphere |
| 13 | infinity | 1.08 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0362103 | -6.0583379E-04 | 4.0174116E-04 | 1.4730508E-04 | -1.2629818E-04 | 3.2022613E-05 | -3.9131878E-06 | 2.3608273E-07 |
| 2 | -2.761466 | -6.0238634E-04 | 1.3114492E-03 | 1.0015586E-04 | -1.0377569E-04 | 1.5186198E-05 | 6.0789718E-07 | -2.7421593E-07 |
| 9 | 7.1469301 | -1.8330303E-03 | -6.7162676E-04 | -2.444334E-04 | -2.340767E-04 | 7.2735733E-05 | -3.9351025E-06 | -1.2144146E-06 |
| 10 | -7.1871509 | -2.5314989E-03 | 3.9248926E-03 | -1.3206635E-03 | 1.8171921E-04 | -1.0381765E-05 | 1.0167E-06 | -1.8806586E-07 |
| 11 | 0.026336 | -4.3344289E-03 | 1.7373363E-03 | 5.3891898E-05 | -2.0677963E-04 | 4.9374395E-05 | -2.4986445E-06 | -3.7585794E-07 |
| 12 | -0.0167865 | -5.4290344E-03 | 3.6620029E-03 | -1.2511728E-03 | 2.4238233E-04 | -2.7369776E-05 | 1.346187E-06 | 1.7729211E-07 |

| surface | A10 |
|---|---|
| 1 | -5.6498884E-09 |
| 2 | 1.5088E-08 |
| 9 | -1.9886882E-07 |
| 10 | -2.4605965E-08 |
| 11 | 3.3987733E-08 |
| 12 | -2.6259422E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 14.3 | mm | 0.0572 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 27.5 | mm | 0.11 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
