# Zoom lens, 9 elements, 1 to 9.67 mm, f/1.66 to 2.8

- lens: US6344932B1/example-10
- source: US6344932B1
- example: Example 10, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.67
- f_number: 1.66 to 2.8
- half_field_deg: 27.8 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 9 elements and 4 aspheric surfaces. The focal length is 1 to 9.67 mm at f/1.66 to 2.8,
with a half field of 27.8 to 3.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 27.8 | 0.14 | 2.32 | 1.29 | 0.61 | 0.9215962 |
| 2 | 5.91 | not given | not given | 1.75 | 0.71 | 0.53 | 1.37 | 0.9281724 |
| 3 | 9.67 | 2.8 | 3.1 | 2.05 | 0.41 | 1.36 | 0.54 | 0.9621111 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.946 | 0.19 | 1.84666 / 23.8 | element 1 |
| 2 | 3.16 | 1.08 | 1.62041 / 60.3 | element 2 |
| 3 | -36.488 | 0.05 | air |  |
| 4 | 2.933 | 0.7 | 1.696797 / 55.5 | element 3 |
| 5 | 9.589 | d5 | air |  |
| 6 | 8.034 | 0.14 | 1.882997 / 40.8 | element 4 |
| 7 | 0.992 | 0.43 | air |  |
| 8 | -1.391 | 0.26 | 1.696797 / 55.5 | element 5, asphere |
| 9 | 1.011 | 0.36 | 1.84666 / 23.8 | element 6 |
| 10 | 6.499 | d10 | air |  |
| 11 | infinity | 0.22 | air | stop |
| 12 | 1.326 | 0.92 | 1.552324 / 63.8 | element 7, asphere |
| 13 | -5.306 | 0.04 | air | asphere |
| 14 | 1.903 | 0.15 | 1.92286 / 18.9 | element 8 |
| 15 | 1.201 | d15 | air |  |
| 16 | 1.831 | 0.58 | 1.496999 / 81.6 | element 9, asphere |
| 17 | -5.134 | d17 | air |  |
| 18 | infinity | 0.44 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.18 | 1.55232 / 63.4 |  |
| 20 | infinity | 0.21 | 1.55671 / 58.6 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | -5.38335 | -2.46508E-01 | -1.99581E-01 | 1.21619E+00 | -2.03661E+00 | 2.20802E+00 |
| 12 | -1.81605 | 3.62631E-02 | -4.15138E-04 | -4.81746E-03 | 2.90392E-03 | 0 |
| 13 | 5.96573 | 1.12156E-02 | 1.14591E-02 | -1.01287E-02 | 4.6139E-03 | 0 |
| 16 | -8.87984 | 1.36771E-01 | -9.73892E-02 | -2.39742E-02 | 1.186E-01 | -6.81917E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 5.91 | mm | 0.0236 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 9.67 | mm | 0.0387 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 9.54266). The
  printed spaces are rounded, and the values change quickly with them.
