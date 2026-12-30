# Zoom lens, 17 elements, 17.55 to 82.51 mm, f/4.1 to 4.97

- lens: US7196853B2/example-1
- source: US7196853B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 82.51
- f_number: 4.1 to 4.97
- half_field_deg: 37.85 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 17 elements and one aspheric surface. The focal length is 17.55 to 82.51 mm
at f/4.1 to 4.97, with a half field of 37.85 to 9.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.55 | 4.1 | 37.85 | 2.15 | 12.92 | 4.71 | 1 | 9.25 | 38.422021 |
| 2 | 36.63 | not given | not given | 15.83 | 5.91 | 3.64 | 5.37 | 4.89 | 46.076067 |
| 3 | 82.51 | 4.97 | 9.4 | 30.27 | 1.83 | 2.35 | 8.77 | 1.48 | 50.249238 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.199 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 45.988 | 7.95 | 1.712995 / 53.9 | element 2 |
| 3 | 579.052 | 0.12 | air |  |
| 4 | 44.008 | 5.3 | 1.772499 / 49.6 | element 3 |
| 5 | 122.296 | d5 | air |  |
| 6 | 115.056 | 1.2 | 1.772499 / 49.6 | element 4 |
| 7 | 10.499 | 5.07 | air |  |
| 8 | -126.527 | 1 | 1.882997 / 40.8 | element 5 |
| 9 | 24.408 | 0.15 | air |  |
| 10 | 16.369 | 6.5 | 1.761821 / 26.5 | element 6 |
| 11 | -25.012 | 0.11 | air |  |
| 12 | -23.378 | 1 | 1.804 / 46.6 | element 7 |
| 13 | 53.261 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 49.724 | 0.8 | 1.804 / 46.6 | element 8 |
| 16 | 14.06 | 3.5 | 1.48749 / 70.2 | element 9 |
| 17 | -43.1 | 0.15 | air |  |
| 18 | 21.634 | 4.2 | 1.48749 / 70.2 | element 10 |
| 19 | -16.072 | 0.9 | 1.84666 / 23.9 | element 11 |
| 20 | -19.909 | d20 | air |  |
| 21 | -44.276 | 2 | 1.84666 / 23.9 | element 12 |
| 22 | -16.791 | 0.8 | 1.72342 / 38 | element 13 |
| 23 | 108.148 | 7.59 | air |  |
| 24 | -17.279 | 1.2 | 1.48749 / 70.2 | element 14 |
| 25 | -32.589 | d25 | air |  |
| 26 | 52.525 | 7.5 | 1.583126 / 59.4 | element 15 |
| 27 | -21.652 | 0.15 | air | asphere |
| 28 | -73.657 | 4.2 | 1.48749 / 70.2 | element 16 |
| 29 | -24.96 | 0.91 | air |  |
| 30 | -19.074 | 1.3 | 1.84666 / 23.9 | element 17 |
| 31 | -40.536 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 27 | -0.125893 | 9.25532E-06 | -3.95378E-10 | -2.816E-12 | -3.43647E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 36.63 | mm | 0.147 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 82.51 | mm | 0.33 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
