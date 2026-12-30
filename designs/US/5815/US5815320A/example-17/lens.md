# Zoom lens, 9 elements, 39.9 to 111.53 mm, f/4 to 8.37

- lens: US5815320A/example-17
- source: US5815320A
- example: Example 17, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.9 to 111.53
- f_number: 4 to 8.37
- half_field_deg: 28.45 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and one
aspheric surface. The focal length is 39.9 to 111.53 mm at f/4 to 8.37, with a half field of 28.45
to 11 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39.9 | 4 | 28.45 | 3.55 | 3.54 | 15.95 | 6.069641 |
| 2 | not given | not given | not given | 14.13 | 2.7 | 7.04 | 26.764265 |
| 3 | 111.53 | 8.37 | 11 | 26.27 | 0.91 | 1.08 | 54.747053 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.2 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 25.79 | 0.7 | air |  |
| 3 | 23.305 | 2.4 | 1.48749 / 70.2 | element 2 |
| 4 | 85.886 | d4 | air |  |
| 5 | infinity | 1.8 | air | stop |
| 6 | -12.893 | 2.24 | 1.51742 / 52.4 | element 3 |
| 7 | -35.766 | 1.51 | air |  |
| 8 | -44.576 | 1.8 | 1.72825 / 28.5 | element 4 |
| 9 | -18.235 | d9 | air |  |
| 10 | 32.919 | 1.1 | 1.84666 / 23.8 | element 5 |
| 11 | 15.271 | 4 | 1.58313 / 59.4 | element 6 |
| 12 | -39.957 | d12 | air | asphere |
| 13 | -28.321 | 2.5 | 1.84666 / 23.8 | element 7 |
| 14 | -19.575 | 0.15 | air |  |
| 15 | -30.748 | 1.4 | 1.713 / 53.8 | element 8 |
| 16 | -99.46 | 4.09 | air |  |
| 17 | -20.25 | 1.7 | 1.7432 / 49.3 | element 9 |
| 18 | -145.856 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -1.801946 | 4.98881E-07 | 7.41598E-18 | -2.3447E-09 | 2.25125E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.9 | mm | 0.16 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 111.53 | mm | 0.446 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- Misprint corrected: A10 of surface 12 is printed as 2.25125 x 10^-111. With 10^-11 the picture on
  the axis is sharper (40 in place of 260 um at the rim of a wide beam). A6, 7.41598 x 10^-18, is
  unusually small too, but no better number was found.
