# Zoom lens, 9 elements, 28.9 to 101.35 mm, f/3.95 to 5.85

- lens: US20040223070A1/example-4
- source: US20040223070A1
- example: Example 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.9 to 101.35
- f_number: 3.95 to 5.85
- half_field_deg: 36.8 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "Zoom lens system". It has 9 elements and one aspheric surface. The
focal length is 28.9 to 101.35 mm at f/3.95 to 5.85, with a half field of 36.8 to 12.05 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10, as in the Zemax file.
- F-number: not given for every position. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.64.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.9 | 3.95 | 36.8 | 3.39 | 19.23 | 7.25 | 0.83 | 38.3865 |
| 2 | 50.07 | not given | not given | 13.42 | 10.24 | 3.27 | 13.15 | 38.3928 |
| 3 | 101.35 | 5.85 | 12.05 | 33.36 | 2.62 | 0.79 | 25.24 | 38.373 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.383 | 7.43 | 1.696797 / 55.5 | element 1 |
| 2 | -157.062 | 1.8 | 1.84666 / 23.9 | element 2 |
| 3 | 496.755 | d3 | air |  |
| 4 | 204.758 | 1.4 | 1.743198 / 49.3 | element 3 |
| 5 | 14.813 | 5.47 | air |  |
| 6 | -57.982 | 1.1 | 1.712995 / 53.9 | element 4 |
| 7 | 30.458 | 0.12 | air |  |
| 8 | 23.898 | 3.39 | 1.84666 / 23.9 | element 5 |
| 9 | 507.665 | d9 | air |  |
| 10 | infinity | 0.4 | air | stop |
| 11 | 36.033 | 2.42 | 1.696797 / 55.5 | element 6 |
| 12 | -66.055 | 0.42 | air |  |
| 13 | -33.405 | 1 | 1.84666 / 23.9 | element 7 |
| 14 | -258.92 | d14 | air |  |
| 15 | 18.494 | 3.74 | 1.48749 / 70.2 | element 8 |
| 16 | -61.289 | 9.58 | air |  |
| 17 | -27.49 | 1.8 | 1.58306 / 30.2 | element 9 |
| 18 | -47.017 | d18 | air | asphere |
| 19 | infinity | 1 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -2.18133 | 5.67081E-05 | 3.13412E-07 | -4.03611E-10 | 2.29649E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.9 | mm | 0.116 | printed | the lens table of Example 4 |
| f_2 | focal length | position 2 | 50.07 | mm | 0.2 | printed | the lens table of Example 4 |
| f_3 | focal length | position 3 | 101.35 | mm | 0.405 | printed | the lens table of Example 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20040223070_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this height.
