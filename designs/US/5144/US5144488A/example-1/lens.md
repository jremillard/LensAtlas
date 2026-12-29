# Zoom lens, 14 elements, 36.3 to 131.7 mm, f/4 to 5.6

- lens: US5144488A/example-1
- source: US5144488A
- example: Example 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.3 to 131.7
- f_number: 4 to 5.6
- half_field_deg: 30.8 to 9.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 36.3 to 131.7 mm at f/4 to 5.6, with a half field of 30.8 to
9.35 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 36.3 | 4 | 30.8 | 2.49 | 19.4 | 4.46 | 47.0884 |
| 2 | 70.58 | 4.9 | 17 | 14.47 | 9.77 | 15.62 | 47.079 |
| 3 | 131.7 | 5.6 | 9.35 | 24.51 | 1.86 | 25.77 | 47.1643 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 191.67 | 2.4 | 1.80518 / 25.4 | element 1 |
| 2 | 58.88 | 7 | 1.60311 / 60.7 | element 2 |
| 3 | -177.75 | 0.12 | air |  |
| 4 | 37.51 | 4.4 | 1.60311 / 60.7 | element 3 |
| 5 | 101.06 | d5 | air |  |
| 6 | 77.15 | 1.25 | 1.7725 / 49.6 | element 4 |
| 7 | 14.7 | 5.15 | air |  |
| 8 | -41.39 | 1 | 1.804 / 46.6 | element 5 |
| 9 | 54.44 | 0.5 | air |  |
| 10 | 28.05 | 4 | 1.80518 / 25.4 | element 6 |
| 11 | -46.42 | 1.1 | air |  |
| 12 | -22.56 | 1 | 1.7725 / 49.6 | element 7 |
| 13 | -103.61 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 28.24 | 3.6 | 1.55962 / 61.2 | element 8 |
| 16 | -325.6 | 0.15 | air |  |
| 17 | 21.64 | 3.3 | 1.51633 / 64.1 | element 9 |
| 18 | 102.66 | 0.4 | air |  |
| 19 | 31.71 | 5.31 | 1.51633 / 64.1 | element 10 |
| 20 | 56.7 | 0.8 | air |  |
| 21 | -2154.79 | 2 | 1.84666 / 23.9 | element 11 |
| 22 | 14.72 | 1.25 | air |  |
| 23 | 19.4 | 4 | 1.64769 / 33.8 | element 12 |
| 24 | -62 | d24 | air | asphere |
| 25 | -23.73 | 1.1 | 1.7859 / 44.2 | element 13 |
| 26 | 624.35 | 4.6 | 1.53256 / 45.9 | element 14 |
| 27 | -20.14 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 24 | 0 | 2.29113E-05 | 1.08793E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.145 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 70.58 | mm | 0.282 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 131.7 | mm | 0.527 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005144488_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with these F-numbers.
