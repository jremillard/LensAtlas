# Zoom lens, 14 elements, 1 to 6.81 mm, f/2.44 to 3.6

- lens: US6931207B2/example-1
- source: US6931207B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 6.81
- f_number: 2.44 to 3.6
- half_field_deg: 37.1 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera having the same".
It has 14 elements and 3 aspheric surfaces. The focal length is 1 to 6.81 mm at f/2.44 to 3.6, with
a half field of 37.1 to 6.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.44 | 37.1 | 0.14 | 3.08 | 0.38 | 1.110269 |
| 2 | 2.34 | not given | not given | 1.99 | 1.28 | 1.52 | 1.281317 |
| 3 | 6.81 | 3.6 | 6.35 | 4.26 | 0.35 | 3.37 | 0.7749603 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.527 | 0.24 | 1.84666 / 23.9 | element 1 |
| 2 | 5.713 | 0.72 | 1.603112 / 60.6 | element 2 |
| 3 | 76.147 | 0.03 | air |  |
| 4 | 5.157 | 0.47 | 1.603112 / 60.6 | element 3 |
| 5 | 15.192 | d5 | air |  |
| 6 | 6.49 | 0.15 | 1.772499 / 49.6 | element 4 |
| 7 | 1.281 | 0.72 | air |  |
| 8 | -5.831 | 0.12 | 1.719995 / 50.2 | element 5 |
| 9 | 2.786 | 0.12 | air |  |
| 10 | 3.332 | 0.43 | 1.8331 / 23.9 | element 6, asphere |
| 11 | -4.317 | 0.09 | air | asphere |
| 12 | -2.477 | 0.11 | 1.772499 / 49.6 | element 7 |
| 13 | -9.143 | d13 | air |  |
| 14 | infinity | 0.11 | air | stop |
| 15 | 1.493 | 0.54 | 1.7433 / 49.3 | element 8, asphere |
| 16 | -13.935 | 0.58 | 1.647689 / 33.8 | element 9 |
| 17 | 1.282 | 0.19 | air |  |
| 18 | 9.211 | 0.11 | 1.84666 / 23.9 | element 10 |
| 19 | 1.768 | 0.49 | 1.701536 / 41.2 | element 11 |
| 20 | -6.078 | 0.49 | air |  |
| 21 | 2.591 | 0.43 | 1.43387 / 95.1 | element 12 |
| 22 | -7.077 | d22 | air |  |
| 23 | 3.491 | 0.35 | 1.804 / 46.6 | element 13 |
| 24 | -13.483 | 0.12 | 1.761821 / 26.5 | element 14 |
| 25 | 14.406 | 0.27 | air |  |
| 26 | infinity | 0.32 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 6.3482 | -3.81929E-04 | -1.75966E-02 | 1.32512E-02 | -1.59689E-02 |
| 11 | -0.636293 | -7.10089E-04 | -2.66405E-03 | -1.75694E-03 | -1.86916E-03 |
| 15 | -0.421759 | -8.89717E-03 | -2.34403E-03 | 1.33403E-02 | -1.47831E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.34 | mm | 0.00936 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 6.81 | mm | 0.0272 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
