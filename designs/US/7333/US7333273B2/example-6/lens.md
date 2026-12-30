# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.45

- lens: US7333273B2/example-6
- source: US7333273B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6 to 5.45
- half_field_deg: 39.09 to 14.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 12 elements and 2 aspheric surfaces. The focal length is 18.5 to 53.4
mm at f/3.6 to 5.45, with a half field of 39.09 to 14.93 degrees. The table gives 3 positions.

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
| 1 | 18.5 | 3.6 | 39.09 | 34.961 | 0.974 | 12.362 | 38.5 |
| 2 | 35 | not given | not given | 9.516 | 6.197 | 7.139 | 50.725 |
| 3 | 53.4 | 5.45 | 14.93 | 1.1 | 11.116 | 2.219 | 63.209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.1663 | 1 | 1.58913 / 61.18 | element 1 |
| 2 | 19.8759 | 0.1 | 1.55389 / 38.09 | element 2 |
| 3 | 17.6687 | 8.7577 | air | asphere |
| 4 | -74.6681 | 1 | 1.51633 / 64.14 | element 3 |
| 5 | 29.9024 | 4.3884 | air |  |
| 6 | 41.8165 | 2.574 | 1.80518 / 25.43 | element 4 |
| 7 | 123.6822 | d7 | air |  |
| 8 | 45.8168 | 2.7826 | 1.48749 / 70.24 | element 5 |
| 9 | -38.5977 | 4.1127 | air |  |
| 10 | 24.3027 | 3.5 | 1.51633 / 64.14 | element 6 |
| 11 | -38.5376 | 1 | 1.84666 / 23.78 | element 7 |
| 12 | -537.5618 | d12 | air |  |
| 13 | infinity | 1.9099 | air | stop |
| 14 | -38.1662 | 2 | 1.84666 / 23.78 | element 8 |
| 15 | -19.0782 | 1 | 1.7725 / 49.61 | element 9 |
| 16 | 60.131 | d16 | air |  |
| 17 | -40 | 1.2188 | 1.58518 / 30.24 | element 10 |
| 18 | -27.7873 | 0.1 | air | asphere |
| 19 | 99.0502 | 4.114 | 1.58913 / 61.18 | element 11 |
| 20 | -17.9625 | 0.1 | air |  |
| 21 | -42.4892 | 1 | 1.84666 / 23.78 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.00191E-05 | 1.95672E-08 | -4.00558E-11 | 1.18346E-13 |
| 18 | 0 | 3.95862E-05 | 1.65623E-07 | -1.92869E-10 | 1.72254E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent has a flare stopper D22 = 0, 12.225 and 24.709 mm behind the last lens surface and
  prints the distance from there to the image, 38.5 mm. The last thickness d22 is the sum.
- The equation of the patent has 1 - kappa y^2/r^2 under the root, which would make kappa = 1 + K.
  Real rays focus only if the printed kappa is K itself, in all seven examples, so it is taken as K.
