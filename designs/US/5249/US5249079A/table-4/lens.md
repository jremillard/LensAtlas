# Zoom lens, 14 elements, 35.9 to 131.5 mm, f/3.61 to 4.56

- lens: US5249079A/table-4
- source: US5249079A
- example: Table 4 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 35.9 to 131.5
- f_number: 3.61 to 4.56
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Lens system". It has 14 elements
with spherical surfaces only. The focal length is 35.9 to 131.5 mm at f/3.61 to 4.56. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 35.9 | 3.608 | not given | 0.823 | 18.996 | 9.041 | 53.2688 |
| 2 | 131.5 | 4.56 | not given | 27.032 | 1.1 | 0.728 | 78.3696 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 155.12197 | 2.2 | 1.80518 / 25.43 | element 1 |
| 2 | 51.21901 | 7.1 | 1.5168 / 64.2 | element 2 |
| 3 | -287.11129 | 0.15 | air |  |
| 4 | 50.297 | 4.5 | 1.7725 / 49.77 | element 3 |
| 5 | 309.92376 | d5 | air |  |
| 6 | 100.68405 | 1.3 | 1.7545 / 51.57 | element 4 |
| 7 | 15.885 | 4.15 | air |  |
| 8 | -96.119 | 1.2 | 1.6968 / 56.47 | element 5 |
| 9 | 44.324 | 0.15 | air |  |
| 10 | 24.656 | 2.7 | 1.84666 / 23.8 | element 6 |
| 11 | 347.43575 | 1.6 | air |  |
| 12 | -30.049 | 1.1 | 1.618 / 63.39 | element 7 |
| 13 | 289.4356 | d13 | air |  |
| 14 | infinity | 1.24 | air | stop |
| 15 | 88.90098 | 2.4 | 1.5168 / 64.2 | element 8 |
| 16 | -52.114 | 0.15 | air |  |
| 17 | 35.739 | 4.2 | 1.54072 / 47.2 | element 9 |
| 18 | -35.739 | 1.2 | 1.7552 / 27.51 | element 10 |
| 19 | 214.30806 | d19 | air |  |
| 20 | 33.161 | 3.18 | 1.60342 / 38 | element 11 |
| 21 | 240.2691 | 7.47 | air |  |
| 22 | -85.75998 | 4.55 | 1.80741 / 31.59 | element 12 |
| 23 | 30.608 | 1.94 | air |  |
| 24 | -196.06305 | 3 | 1.5168 / 64.2 | element 13 |
| 25 | -29.783 | 0.2 | air |  |
| 26 | 38.452 | 4.2 | 1.51742 / 52.2 | element 14 |
| 27 | -166.695 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.9 | mm | 0.144 | printed | the lens table of Table 4 |
| f_2 | focal length | position 2 | 131.5 | mm | 0.526 | printed | the lens table of Table 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005249079_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
