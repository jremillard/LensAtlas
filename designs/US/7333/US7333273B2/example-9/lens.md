# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.42

- lens: US7333273B2/example-9
- source: US7333273B2
- example: Example 9, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6 to 5.42
- half_field_deg: 39.09 to 14.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 12 elements and 2 aspheric surfaces. The focal length is 18.5 to 53.4
mm at f/3.6 to 5.42, with a half field of 39.09 to 14.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 39.09 | 37.703 | 1.071 | 12.934 | 38.5 |
| 2 | 35 | not given | not given | 11.76 | 7.105 | 6.912 | 50.241 |
| 3 | 53.4 | 5.42 | 14.93 | 2.971 | 12.123 | 1.874 | 63.593 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.2844 | 1 | 1.6727 / 32.1 | element 1 |
| 2 | 20.5207 | 0.1 | 1.55389 / 38.09 | element 2 |
| 3 | 17.9384 | 9.0668 | air | asphere |
| 4 | -53.4082 | 1 | 1.51633 / 64.15 | element 3 |
| 5 | 29.2891 | 3.2796 | air |  |
| 6 | 40.2136 | 3.276 | 1.84666 / 23.78 | element 4 |
| 7 | 260.6866 | d7 | air |  |
| 8 | 36.9155 | 3.1184 | 1.581439 / 40.75 | element 5 |
| 9 | -41.8216 | 0.1027 | air |  |
| 10 | 30.8834 | 4 | 1.51633 / 64.14 | element 6 |
| 11 | -27.5191 | 1 | 1.80518 / 25.43 | element 7 |
| 12 | 293.1614 | d12 | air |  |
| 13 | infinity | 1.8112 | air | stop |
| 14 | -49.1649 | 2 | 1.80518 / 25.43 | element 8 |
| 15 | -22.312 | 1 | 1.7725 / 49.61 | element 9 |
| 16 | 69.0171 | d16 | air |  |
| 17 | -162.8962 | 2.1812 | 1.52538 / 56.31 | element 10 |
| 18 | -26.8044 | 0.1 | air | asphere |
| 19 | 323.043 | 3.8457 | 1.51633 / 64.14 | element 11 |
| 20 | -18.2256 | 0.1 | air |  |
| 21 | -33.3681 | 1 | 1.80518 / 25.43 | element 12 |
| 22 | -555.4187 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 6.92835E-06 | 1.00707E-08 | -3.25392E-11 | 1.47666E-14 |
| 18 | 0 | 3.71384E-05 | 1.05201E-07 | 4.31819E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent has a flare stopper D22 = 0, 11.741 and 25.093 mm behind the last lens surface and
  prints the distance from there to the image, 38.5 mm. The last thickness d22 is the sum.
- The equation of the patent has 1 - kappa y^2/r^2 under the root, which would make kappa = 1 + K.
  Real rays focus only if the printed kappa is K itself, in all seven examples, so it is taken as K.
