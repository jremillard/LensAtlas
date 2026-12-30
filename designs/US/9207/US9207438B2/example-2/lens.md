# Zoom lens, 17 elements, 18.6 to 193.3 mm, f/3.45 to 5.88

- lens: US9207438B2/example-2
- source: US9207438B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 193.3
- f_number: 3.45 to 5.88
- half_field_deg: 18.145 to 2.02
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pick-up apparatus having
the same". It has 17 elements and 3 aspheric surfaces. The focal length is 18.6 to 193.3 mm at
f/3.45 to 5.88, with a half field of 18.145 to 2.02 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d19 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.45 | 18.145 | 1.19 | 2.12 | 27.13 | 2.5 | 7.55 | 41.448394 |
| 2 | 60.56 | 4.86 | 6.355 | 30.52 | 3.67 | 12.86 | 8.11 | 1.94 | 58.901262 |
| 3 | 193.3 | 5.88 | 2.02 | 53.84 | 10.03 | 2.5 | 9.46 | 0.59 | 73.631723 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.678 | 2 | 1.8061 / 33.3 | element 1 |
| 2 | 53.1 | 9.17 | 1.497 / 81.5 | element 2 |
| 3 | -403.597 | 0.15 | air |  |
| 4 | 51.417 | 6.86 | 1.60311 / 60.6 | element 3 |
| 5 | 312.464 | d5 | air |  |
| 6 | 204.094 | 1.2 | 1.83481 / 42.7 | element 4, asphere |
| 7 | 16.037 | 5.88 | air |  |
| 8 | -60.806 | 0.9 | 1.7725 / 49.6 | element 5 |
| 9 | 35.697 | 0.15 | air |  |
| 10 | 29.006 | 6.15 | 1.84666 / 23.9 | element 6 |
| 11 | -34.331 | d11 | air |  |
| 12 | -24.478 | 0.85 | 1.816 / 46.6 | element 7, asphere |
| 13 | 6538.582 | d13 | air |  |
| 14 | infinity | 0.59 | air | stop |
| 15 | 46.351 | 3.05 | 1.618 / 63.3 | element 8 |
| 16 | -50.401 | 0.15 | air |  |
| 17 | 25.007 | 0.9 | 1.80518 / 25.4 | element 9 |
| 18 | 14.752 | 4.42 | 1.48749 / 70.2 | element 10 |
| 19 | -139.568 | d19 | air |  |
| 20 | -44.487 | 0.7 | 1.713 / 53.9 | element 11 |
| 21 | 14.943 | 2.45 | 1.8061 / 33.3 | element 12 |
| 22 | 60.441 | 2.66 | air |  |
| 23 | -21.786 | 1.1 | 1.83481 / 42.7 | element 13 |
| 24 | -39.714 | d24 | air |  |
| 25 | 49.77 | 5.22 | 1.497 / 81.5 | element 14 |
| 26 | -27.557 | 0.2 | air |  |
| 27 | 35.444 | 5.76 | 1.5924 / 68.3 | element 15 |
| 28 | -62.293 | 1.3 | 1.83481 / 42.7 | element 16 |
| 29 | 32.446 | 1 | air |  |
| 30 | 52.468 | 2.96 | 1.58313 / 59.4 | element 17 |
| 31 | -102.383 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.80273E-06 | 2.12313E-09 | 4.28129E-11 | 1.22741E-13 |
| 12 | 0 | 7.39991E-06 | 9.48141E-09 | 2.1077E-11 | 3.36651E-13 |
| 31 | 0 | 1.94025E-05 | 4.76423E-09 | 3.78784E-10 | -1.17111E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 193.3 | mm | 0.773 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 60.56 | mm | 0.242 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Corrected: d5 at position 2.** The patent prints 0.52. It is 30.52: only so the spaces add up to
  the printed length of 181.75 and the focal length is 60.56.
