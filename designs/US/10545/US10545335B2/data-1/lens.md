# Zoom lens, 15 elements, 6.4 to 122.14 mm, f/2.06 to 4.12

- lens: US10545335B2/data-1
- source: US10545335B2
- example: Data 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, odd asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.4 to 122.14
- f_number: 2.06 to 4.12
- half_field_deg: 36.16 to 2.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Optical system, and image pickup apparatus
and image pickup system including the same". It has 15 elements and 6 aspheric surfaces. The focal
length is 6.4 to 122.14 mm at f/2.06 to 4.12, with a half field of 36.16 to 2.58 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 587.6 nm, first order. A negative C2 focuses. C2 to C10 of the patent
  (A2 to A10 there) are the same numbers.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d23 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.4 | 2.06 | 36.16 | 0.6 | 17.47 | 17.63 | 2 | 10.47 |
| 2 | 47.97 | 3.58 | 6.54 | 25.24 | 0.85 | 6.84 | 10.98 | 3.36 |
| 3 | 122.14 | 4.12 | 2.58 | 31.94 | 0.8 | 0.6 | 2 | 12.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 162.733 | 1.5 | 1.85478 / 24.8 | element 1 |
| 2 | 42.441 | 4.82 | 1.7725 / 49.6 | element 2 |
| 3 | -176.784 | 0.15 | air |  |
| 4 | 31.03 | 2.73 | 1.804 / 46.6 | element 3 |
| 5 | 62.13 | d5 | air |  |
| 6 | 53.03 | 0.65 | 1.883 / 40.8 | element 4 |
| 7 | 10.663 | 3.04 | air |  |
| 8 | -39.841 | 0.8 | 1.7725 / 49.6 | element 5, asphere |
| 9 | 131.643 | 1.99 | air | asphere |
| 10 | -12.769 | 0.5 | 1.6968 / 55.5 | element 6 |
| 11 | 58.578 | 0.49 | air |  |
| 12 | 44.559 | 1.55 | 1.95906 / 17.5 | element 7 |
| 13 | -47.716 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 14.492 | 2.23 | 1.88202 / 37.2 | element 8, asphere |
| 16 | 35.17 | 0.17 | air | asphere |
| 17 | 17.497 | 2.32 | 1.48749 / 70.2 | element 9 |
| 18 | 176.882 | 0.31 | air |  |
| 19 | 14.78 | 1.66 | 1.497 / 81.5 | element 10 |
| 20 | 30.162 | 0.5 | 2.00069 / 25.5 | element 11 |
| 21 | 9.317 | 0.5 | air |  |
| 22 | 10.296 | 3.87 | 1.497 / 81.5 | element 12, asphere |
| 23 | -24.797 | d23 | air | asphere |
| 24 | 69.016 | 0.45 | 1.883 / 40.8 | element 13 |
| 25 | 9.819 | 1.05 | 1.89286 / 20.4 | element 14 |
| 26 | 12.189 | d26 | air |  |
| 27 | 12.093 | 4.28 | 1.497 / 81.5 | element 15 |
| 28 | -67.237 | 2.48 | air |  |
| 29 | infinity | 1.72 | 1.515 / 70 |  |
| 30 | infinity | 2.08 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 8 | -4.47637 | 0 | 1.46851E-05 | 0 | 7.39012E-08 | 0 | -4.58297E-09 | 0 |
| 9 | -1.97936 | 5.13211E-05 | 0 | 5.02218E-06 | 0 | -6.95625E-08 | 0 | 0 |
| 15 | -0.0255124 | 3.4992E-06 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | -1.93738 | 4.32679E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 22 | 0.818784 | -1.39872E-04 | 0 | -4.46451E-07 | 0 | -3.37644E-08 | 0 | 0 |
| 23 | -34.8068 | -1.83963E-04 | 0 | 8.18669E-06 | 0 | -1.80381E-07 | 0 | 2.33486E-09 |

Diffractive surface:

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -1.63156E-04 | 7.33797E-08 | -1.13068E-10 | -9.63136E-14 | 9.97824E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.4 | mm | 0.05 | printed | lens table of Data 1 in text.md |
| f_2 | focal length | position 2 | 47.97 | mm | 0.192 | printed | lens table of Data 1 in text.md |
| f_3 | focal length | position 3 | 122.14 | mm | 0.489 | printed | lens table of Data 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed focal lengths and the image distance come out at all three positions with the
  diffractive surface, and not without it. Without it `f_2` and `f_3` differ.
