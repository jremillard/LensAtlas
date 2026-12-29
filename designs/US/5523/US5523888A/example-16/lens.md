# Zoom lens, 11 elements, 28.8 to 101.9 mm, f/4.3 to 9

- lens: US5523888A/example-16
- source: US5523888A
- example: Example 16, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 101.9
- f_number: 4.3 to 9
- half_field_deg: 36.9 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 2 aspheric
surfaces. The focal length is 28.8 to 101.9 mm at f/4.3 to 9, with a half field of 36.9 to 12
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d15 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.3 | 36.9 | 11.5 | 3 | 8.23 | 7.442538 |
| 2 | 64.17 | not given | not given | 8.18 | 5.48 | 3.28 | 26.4728 |
| 3 | 101.9 | 9 | 12 | 0.84 | 9.16 | 0.89 | 52.93716 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3404.17 | 2.3 | 1.62004 / 36.3 | element 1 |
| 2 | -57.38 | 0.7 | air |  |
| 3 | -36.48 | 1.2 | 1.77249 / 49.6 | element 2 |
| 4 | 32.86 | 2.5 | 1.84666 / 23.8 | element 3 |
| 5 | 122.84 | d5 | air |  |
| 6 | 18.9 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 12.83 | 3.7 | 1.48749 / 70.2 | element 5 |
| 8 | -30.3 | 0.8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -24.3 | 1 | 1.80518 / 25.4 | element 6, asphere |
| 11 | -50.4 | 0.33 | air |  |
| 12 | -26.42 | 6.34 | 1.56883 / 56.3 | element 7 |
| 13 | -11.46 | 0.3 | air |  |
| 14 | -20.57 | 2.4 | 1.58312 / 59.4 | element 8, asphere |
| 15 | -14.03 | d15 | air |  |
| 16 | -33.15 | 2.8 | 1.76182 / 26.5 | element 9 |
| 17 | -17.96 | 0.48 | air |  |
| 18 | -28.79 | 1.3 | 1.804 / 46.6 | element 10 |
| 19 | -191.8 | 4.92 | air |  |
| 20 | -14.04 | 1.5 | 1.71299 / 53.8 | element 11 |
| 21 | 496.93 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 4.423 | -1.338E-04 | -1.129E-06 | -1.539E-08 |
| 14 | 1.573 | 1.443E-05 | 2.847E-07 | 8.847E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 16 in text.md |
| f_2 | focal length | position 2 | 64.17 | mm | 0.257 | printed | lens table of Example 16 in text.md |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | lens table of Example 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 53.953), `f_3`
  (calculated 101.164). Position 2 fits with d5 = 2.18, so the printed 8.18 is probably a misprint.
  At position 3 another printed value is slightly off.
