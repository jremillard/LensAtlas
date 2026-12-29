# Zoom lens, 17 elements, 17.55 to 82.48 mm, f/4 to 5.77

- lens: US20060023317A1/embodiment-1
- source: US20060023317A1
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 82.48
- f_number: 4 to 5.77
- half_field_deg: 37.85 to 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
using the same". It has 17 elements and 2 aspheric surfaces. The focal length is 17.55 to 82.48 mm
at f/4 to 5.77, with a half field of 37.85 to 9.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 13.65.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.55 | 4 | 37.85 | 2.15 | 14.25 | 4.28 | 0.8 | 8.51 | 38.0836 |
| 2 | 35 | 4.45 | not given | 14.6 | 8.92 | 1.72 | 5.17 | 4.14 | 45.2694 |
| 3 | 82.48 | 5.77 | 9.4 | 29.74 | 2.92 | 1.74 | 8.72 | 0.59 | 50.867 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.77 | 1.4 | 1.8467 / 23.9 | element 1 |
| 2 | 47.288 | 7.75 | 1.6031 / 60.6 | element 2 |
| 3 | infinity | 0.12 | air |  |
| 4 | 42.152 | 5.6 | 1.734 / 51.5 | element 3 |
| 5 | 133.136 | d5 | air |  |
| 6 | 154.643 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 10.222 | 5.02 | air |  |
| 8 | -92.741 | 1 | 1.883 / 40.8 | element 5 |
| 9 | 26.583 | 0.15 | air |  |
| 10 | 16.82 | 5.5 | 1.8052 / 25.4 | element 6 |
| 11 | -42.034 | 0.05 | air |  |
| 12 | -39.123 | 1 | 1.804 / 46.6 | element 7 |
| 13 | 52.275 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 47.384 | 0.8 | 1.72 / 50.2 | element 8 |
| 16 | 13.423 | 2.85 | 1.4875 / 70.2 | element 9 |
| 17 | -69.538 | 0.15 | air |  |
| 18 | 22.286 | 4.3 | 1.4875 / 70.2 | element 10 |
| 19 | -11.903 | 0.9 | 1.6889 / 31.1 | element 11 |
| 20 | -18.297 | d20 | air |  |
| 21 | -64.282 | 2 | 1.8467 / 23.9 | element 12 |
| 22 | -17.706 | 0.8 | 1.762 / 40.1 | element 13 |
| 23 | 79.572 | 8.7 | air |  |
| 24 | -17.203 | 1.2 | 1.6031 / 60.6 | element 14 |
| 25 | -31.365 | d25 | air |  |
| 26 | 45.342 | 8.25 | 1.5831 / 59.4 | element 15, asphere |
| 27 | -18.94 | 2.01 | air | asphere |
| 28 | -28.057 | 3.5 | 1.4875 / 70.2 | element 16 |
| 29 | -17.051 | 2.1 | 1.8467 / 23.9 | element 17 |
| 30 | -34.364 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 26 | 2.291 | -7.384E-06 | 9.674E-09 | -1.371E-10 | 2.396E-13 | 8.332E-16 |
| 27 | -0.1619 | 1.514E-05 | 3.849E-08 | -1.638E-10 | 3.147E-13 | 1.097E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 82.48 | mm | 0.33 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20060023317_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with these F-numbers.
