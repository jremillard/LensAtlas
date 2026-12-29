# Zoom lens, 12 elements, 1 to 16.19 mm, f/1.65 to 2.61

- lens: US6084722A/example-3
- source: US6084722A
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.19
- f_number: 1.65 to 2.61
- half_field_deg: 27.95 to 1.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type and image pickup
apparatus". It has 12 elements and 2 aspheric surfaces. The focal length is 1 to 16.19 mm at f/1.65
to 2.61, with a half field of 27.95 to 1.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 27.95 | 0.17 | 7.88 | 4.34 | 0.71 | 0.2767397 |
| 2 | 7.57 | not given | not given | 6.54 | 1.51 | 3.39 | 1.66 | 0.2821439 |
| 3 | 16.19 | 2.61 | 1.9 | 7.75 | 0.3 | 4.36 | 0.68 | 0.2930139 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.036 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 7.631 | 0.97 | 1.603112 / 60.7 | element 2 |
| 3 | -155.73 | 0.04 | air |  |
| 4 | 7.103 | 0.58 | 1.696797 / 55.5 | element 3 |
| 5 | 17.488 | d5 | air |  |
| 6 | 13.561 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.601 | 0.49 | air |  |
| 8 | -12.712 | 0.16 | 1.882997 / 40.8 | element 5 |
| 9 | 11.388 | 0.22 | air |  |
| 10 | -3.652 | 0.16 | 1.696797 / 55.5 | element 6 |
| 11 | -11014.139 | 0.09 | air |  |
| 12 | 5.63 | 0.42 | 1.84666 / 23.8 | element 7 |
| 13 | -7.298 | d13 | air |  |
| 14 | infinity | 0.59 | air | stop |
| 15 | -5.232 | 0.18 | 1.696797 / 55.5 | element 8 |
| 16 | 15.564 | 0.21 | air |  |
| 17 | 6.357 | 0.81 | 1.583126 / 59.4 | element 9, asphere |
| 18 | -4.38 | d18 | air |  |
| 19 | 8.122 | 0.51 | 1.583126 / 59.4 | element 10, asphere |
| 20 | -21.255 | 0.04 | air |  |
| 21 | 4.496 | 0.18 | 1.84666 / 23.8 | element 11 |
| 22 | 2.655 | 0.96 | 1.48749 / 70.2 | element 12 |
| 23 | -11.454 | d23 | air |  |
| 24 | infinity | 0.35 | 1.51633 / 64.2 |  |
| 25 | infinity | 0.71 | air |  |
| 26 | infinity | 0.24 | 1.55 / 60 |  |
| 27 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 28 | infinity | 0.43 | 1.52 / 64 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0.590044 | -4.61834E-03 | 2.73104E-05 | 1.83072E-05 | -8.59214E-07 |
| 19 | 9.96953 | -2.82918E-03 | -1.47398E-04 | -4.21392E-06 | -9.02354E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 7.57 | mm | 0.0303 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 16.19 | mm | 0.0648 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 16.1247). The
  printed spaces are rounded, and the values change quickly with them.
