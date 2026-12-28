# Zoom lens, 15 elements, 17.5 to 34.08 mm

- lens: US5710669A/example-11
- source: US5710669A
- example: Example 11 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.5 to 34.08
- f_number: not given
- half_field_deg: 51.05 to 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle zoom lens". It has 15 elements and
2 aspheric surfaces. The focal length is 17.5 to 34.08 mm, with a half field of 51.05 to 32.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d18 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 17.5 | not given | 51.05 | 19.15 | 0.8 | 7.83 | 40.048 |
| 2 | 27.45 | not given | not given | 5.23 | 5.96 | 2.66 | 50.7633 |
| 3 | 34.08 | not given | 32.4 | 1.12 | 8.75 | 0.13 | 57.865 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.25 | 2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 19.12 | 15.74 | air |  |
| 3 | -55.16 | 1.2 | 1.83481 / 42.7 | element 2 |
| 4 | 114.52 | 1.7 | air |  |
| 5 | 168.53 | 3 | 1.80518 / 25.4 | element 3 |
| 6 | -113.04 | d6 | air |  |
| 7 | 111.84 | 1 | 1.85026 / 32.3 | element 4 |
| 8 | 26.55 | 4.5 | 1.48749 / 70.2 | element 5 |
| 9 | -85.81 | 0.15 | air |  |
| 10 | 36.27 | 4.35 | 1.744 / 44.8 | element 6 |
| 11 | -73.04 | d11 | air |  |
| 12 | infinity | 2.41 | air | stop |
| 13 | -80.87 | 1.2 | 1.883 / 40.8 | element 7 |
| 14 | 172.47 | 2.13 | air |  |
| 15 | -35 | 2.1 | 1.6968 / 55.5 | element 8 |
| 16 | 29.9 | 4.2 | 1.84666 / 23.9 | element 9 |
| 17 | -142.6 | 1.5 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 28.75 | 4.76 | 1.497 / 81.6 | element 10 |
| 20 | 127.85 | 5.62 | 1.713 / 53.8 | element 11 |
| 21 | -29.07 | 1.2 | 1.84666 / 23.8 | element 12 |
| 22 | -86.56 | 0.2 | air |  |
| 23 | 42.85 | 1.3 | 1.84666 / 23.8 | element 13 |
| 24 | 24.58 | 1.32 | air |  |
| 25 | 34.67 | 7.45 | 1.48749 / 70.2 | element 14 |
| 26 | -32.09 | 1.6 | 1.834 / 37.2 | element 15 |
| 27 | -51.54 | d27 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.373E-06 | -4.109E-09 | 7.289E-12 | -4.049E-15 | 5.018E-18 | 0 |
| 27 | 0 | 9.765E-06 | 1.654E-08 | -1.272E-10 | 1.632E-12 | -7.311E-15 | 1.347E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.5 | mm | 0.07 | printed | the lens table of Example 11 |
| f_2 | focal length | position 2 | 27.45 | mm | 0.11 | printed | the lens table of Example 11 |
| f_3 | focal length | position 3 | 34.08 | mm | 0.136 | printed | the lens table of Example 11 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005710669_Example11P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f_3` (calculated 33.9075). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
