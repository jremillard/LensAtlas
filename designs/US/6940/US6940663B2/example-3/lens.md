# Zoom lens, 9 elements, 39.2 to 174.48 mm, f/5.76 to 13.18

- lens: US6940663B2/example-3
- source: US6940663B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 174.48
- f_number: 5.76 to 13.18
- half_field_deg: 28.9 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 39.2 to 174.48 mm at f/5.76 to 13.18, with a half field of
28.9 to 7.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39.2 | 5.76 | 28.9 | 2.35 | 12.75 | 9.75484 |
| 2 | 82.48 | not given | not given | 9.76 | 5.34 | 35.019188 |
| 3 | 174.48 | 13.18 | 7.05 | 14.21 | 0.9 | 86.884202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -35.689 | 0.9 | 1.805181 / 25.4 | element 1 |
| 2 | -56.236 | 0.15 | air |  |
| 3 | 21.872 | 2.7 | 1.48749 / 70.2 | element 2 |
| 4 | -106.884 | d4 | air |  |
| 5 | -22.591 | 0.8 | 1.800999 / 35 | element 3 |
| 6 | 88.749 | 1.8 | 1.84666 / 23.8 | element 4 |
| 7 | -27.877 | 1.32 | air |  |
| 8 | -35.528 | 2.2 | 1.51633 / 64.1 | element 5 |
| 9 | -9.968 | 0.8 | 1.834 / 37.2 | element 6 |
| 10 | -31.609 | 1.48 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 68.985 | 3.1 | 1.51948 / 61.8 | element 7 |
| 13 | -13.819 | d13 | air | asphere |
| 14 | -57.289 | 2.7 | 1.58306 / 30.2 | element 8 |
| 15 | -30.479 | 2.73 | air | asphere |
| 16 | -10.654 | 1.2 | 1.651597 / 58.5 | element 9 |
| 17 | 225.539 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0.000000118363 | 5.5501E-05 | 3.08495E-07 | -9.39367E-09 | 1.14901E-10 |
| 15 | -0.000000160824 | -9.20055E-05 | -3.71847E-07 | 7.86843E-10 | -5.77324E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 82.48 | mm | 0.33 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 174.48 | mm | 0.698 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The formula of the asphere is printed with "D h^7"; this is taken as a misprint of h^8, since all
  its other powers are even.
