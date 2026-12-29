# Zoom lens, 11 elements, 1 to 9.75 mm, f/1.85 to 2.46

- lens: US6473231B2/example-1
- source: US6473231B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.75
- f_number: 1.85 to 2.46
- half_field_deg: 30.25 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable magnification optical system having
image stabilizing function". It has 11 elements and 3 aspheric surfaces. The focal length is 1 to
9.75 mm at f/1.85 to 2.46, with a half field of 30.25 to 3.4 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.25 | 0.14 | 2.65 | 1.34 | 0.2589692 |
| 2 | 4.61 | not given | not given | 2.06 | 0.73 | 0.52 | 1.088707 |
| 3 | 9.75 | 2.46 | 3.4 | 2.6 | 0.19 | 1.36 | 0.2785681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.404 | 0.18 | 1.84666 / 23.8 | element 1 |
| 2 | 4.052 | 1.21 | 1.71299 / 53.8 | element 2 |
| 3 | -17.341 | 0.04 | air |  |
| 4 | 3.15 | 0.6 | 1.77249 / 49.6 | element 3 |
| 5 | 6.789 | d5 | air |  |
| 6 | 4.605 | 0.14 | 1.88299 / 40.8 | element 4 |
| 7 | 1.042 | 0.54 | air |  |
| 8 | -1.239 | 0.12 | 1.71299 / 53.8 | element 5 |
| 9 | 1.474 | 0.44 | 1.84666 / 23.8 | element 6 |
| 10 | -10.154 | d10 | air |  |
| 11 | infinity | 0.33 | air | stop |
| 12 | 1.589 | 0.86 | 1.6691 / 55.4 | element 7, asphere |
| 13 | -20.729 | 0.04 | air |  |
| 14 | 2.119 | 0.14 | 1.84666 / 23.8 | element 8 |
| 15 | 1.189 | 0.21 | air |  |
| 16 | 2.082 | 0.4 | 1.58312 / 59.4 | element 9 |
| 17 | 4.282 | d17 | air | asphere |
| 18 | 2.376 | 0.64 | 1.58312 / 59.4 | element 10, asphere |
| 19 | -1.744 | 0.12 | 1.84666 / 23.8 | element 11 |
| 20 | -3.655 | 0.71 | air |  |
| 21 | infinity | 0.88 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -3.068 | 6.133E-02 | -1.048E-02 | -4.205E-03 | 2.343E-03 |
| 17 | -59.48 | 7.172E-02 | -5.099E-02 | 5.965E-03 | 0 |
| 18 | -4.437 | 3.052E-02 | -6.496E-03 | 9.474E-03 | -1.915E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 4.61 | mm | 0.0184 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 9.75 | mm | 0.039 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 9.67329). The
  printed spaces are rounded, and the values change quickly with them.
