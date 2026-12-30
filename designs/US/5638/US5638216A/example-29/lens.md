# Zoom lens, 9 elements, 1 to 7.6 mm, f/1.85 to 2.53

- lens: US5638216A/example-29
- source: US5638216A
- example: Example 29, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.85 to 2.53
- half_field_deg: 25.55 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 2 aspheric
surfaces. The focal length is 1 to 7.6 mm at f/1.85 to 2.53, with a half field of 25.55 to 3.6
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 25.55 | 0.16 | 2.38 | 0.88 | 0.971707 |
| 2 | 2.99 | not given | not given | 1.52 | 1.02 | 0.29 | 1.566208 |
| 3 | 7.6 | 2.53 | 3.6 | 2.32 | 0.22 | 1.05 | 0.796449 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.171 | 0.1592 | 1.80518 / 25.4 | element 1 |
| 2 | 3.192 | 0.6688 | 1.60311 / 60.7 | element 2 |
| 3 | -18.159 | 0.0318 | air |  |
| 4 | 2.408 | 0.414 | 1.6935 / 53.2 | element 3 |
| 5 | 5.032 | d5 | air |  |
| 6 | 3.487 | 0.0796 | 1.883 / 40.8 | element 4 |
| 7 | 0.966 | 0.4051 | air |  |
| 8 | -1.463 | 0.0796 | 1.60311 / 60.7 | element 5 |
| 9 | 1.463 | 0.1752 | air |  |
| 10 | 2.017 | 0.2229 | 1.84666 / 23.8 | element 6 |
| 11 | 28.48 | d11 | air |  |
| 12 | infinity | 0.1911 | air | stop |
| 13 | 2.539 | 0.4936 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -3.802 | d14 | air |  |
| 15 | 5.525 | 0.0796 | 1.84666 / 23.8 | element 8 |
| 16 | 1.567 | 0.5573 | 1.58313 / 59.4 | element 9 |
| 17 | -2.347 | 0.7484 | air | asphere |
| 18 | infinity | 0.8439 | 1.51633 / 64.1 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -0.002521 | -3.515E-02 | -8.875E-04 | 8.008E-04 |
| 17 | 0.1254 | 1.253E-02 | 1.413E-02 | -1.56E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 29 in text.md |
| f_2 | focal length | position 2 | 2.99 | mm | 0.012 | printed | lens table of Example 29 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.051 | printed | lens table of Example 29 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The list of aspheric coefficients repeats the radius of surface 13 as 2.450. With 2.539 of the
  lens table the printed focal lengths follow, so 2.539 is taken.
- The coefficients B, C and D are taken for the powers 4, 6 and 8, as the equation and the other
  examples of the patent have them. With the powers 4, 5 and 6 the picture would be a little
  sharper.
