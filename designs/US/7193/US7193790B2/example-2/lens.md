# Zoom lens, 9 elements, 5.8 to 32.4 mm, f/2.88 to 4.9

- lens: US7193790B2/example-2
- source: US7193790B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 32.4
- f_number: 2.88 to 4.9
- half_field_deg: 31.6 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 9 elements and 4 aspheric surfaces. The focal length is 5.8 to 32.4 mm
at f/2.88 to 4.9, with a half field of 31.6 to 6.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.88 | 31.6 | 0.4 | 15.35 | 5.48 | 1.263731 |
| 2 | 22.55 | not given | not given | 13.9 | 2.35 | 10.18 | 3.276831 |
| 3 | 32.4 | 4.9 | 6.3 | 16.09 | 0.89 | 14.87 | 1.851401 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.537 | 0.8 | 1.84666 / 23.9 | element 1 |
| 2 | 18.301 | 3 | 1.696797 / 55.5 | element 2 |
| 3 | 73177.959 | d3 | air | asphere |
| 4 | 39.338 | 0.65 | 1.882997 / 40.8 | element 3 |
| 5 | 6.395 | 2.8 | air |  |
| 6 | -17.35 | 0.6 | 1.48749 / 70.2 | element 4 |
| 7 | 17.191 | 0.6 | air |  |
| 8 | 12.713 | 1.7 | 1.84666 / 23.9 | element 5 |
| 9 | 78.231 | d9 | air |  |
| 10 | infinity | -0.4 | air | stop |
| 11 | 7.233 | 2.3 | 1.58913 / 61.1 | element 6, asphere |
| 12 | -18.161 | 0.1 | air | asphere |
| 13 | 4.88 | 1.7 | 1.48749 / 70.2 | element 7 |
| 14 | 11.832 | 1.1 | 1.84666 / 23.9 | element 8 |
| 15 | 3.525 | d15 | air |  |
| 16 | 10.58 | 2 | 1.7433 / 49.3 | element 9, asphere |
| 17 | 72.11 | 1.38 | air |  |
| 18 | infinity | 0.36 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.36 | air |  |
| 20 | infinity | 0.58 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1597240 | 1.42828E-06 | -1.81062E-09 | 0 | 0 |
| 11 | -0.744163 | -7.95191E-05 | -1.11603E-06 | 1.05448E-06 | -5.43135E-08 |
| 12 | 0 | 1.67249E-04 | 1.30557E-05 | -6.14383E-07 | 0 |
| 16 | 0 | 4.36404E-05 | 2.71512E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 22.55 | mm | 0.0902 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 32.4 | mm | 0.13 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
