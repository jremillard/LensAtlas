# Zoom lens, 6 elements, 5.8 to 17.41 mm, f/2.75 to 5.05

- lens: US7307795B2/example-2
- source: US7307795B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 17.41
- f_number: 2.75 to 5.05
- half_field_deg: 31.45 to 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 6 elements and 3 aspheric surfaces. The focal length is 5.8 to 17.41 mm at f/2.75
to 5.05, with a half field of 31.45 to 11.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.75 | 31.45 | 10.79 | 4.12 | 2.63 | 0.99485 |
| 2 | 14.74 | not given | not given | 1.8 | 13.54 | 1.35 | 0.993114 |
| 3 | 17.41 | 5.05 | 11.55 | 0.84 | 15.94 | 1.25 | 0.977292 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.23 | 1.3 | 1.86 / 41 | element 1, asphere |
| 2 | 4.416 | 1.2 | air | asphere |
| 3 | 6.152 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 11.714 | d4 | air |  |
| 5 | infinity | -0.45 | air | stop |
| 6 | 4.045 | 1.7 | 1.86 / 41 | element 3, asphere |
| 7 | 195.838 | 0.6 | 1.805181 / 25.4 | element 4 |
| 8 | 3.379 | 0.64 | air |  |
| 9 | 12.03 | 1.3 | 1.696797 / 55.5 | element 5 |
| 10 | -14.496 | d10 | air |  |
| 11 | 18.026 | 1.25 | 1.603112 / 60.6 | element 6 |
| 12 | -108.204 | d12 | air |  |
| 13 | infinity | 1.9 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.80275E-04 | -2.88598E-06 | 1.46272E-08 |
| 2 | -1.3925 | 1.85779E-03 | 1.54737E-05 | 4.32845E-07 |
| 6 | -0.331345 | -3.39723E-05 | -6.42158E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.74 | mm | 0.059 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.41 | mm | 0.0696 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
