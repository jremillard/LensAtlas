# Zoom lens, 15 elements, 20.6 to 34 mm, f/2.8

- lens: US5000550A/example-1
- source: US5000550A
- example: Example 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.6 to 34
- f_number: 2.8
- half_field_deg: 46.4 to 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Wide-angle type zoom lens having inner-focus
lens". It has 15 elements and one aspheric surface. The focal length is 20.6 to 34 mm at f/2.8, with
a half field of 46.5 to 32.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 20.6 | 2.8 | 46.4 | 17.415 | 2.307 | 5.9 | 39.2801 |
| 2 | 27.2 | 2.8 | 38.5 | 7.016 | 4.747 | 3.46 | 44.4325 |
| 3 | 34 | 2.8 | 32.4 | 1.012 | 7.187 | 1.02 | 49.5852 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62 | 2.2 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 20.619 | 10.4 | air |  |
| 3 | -394.519 | 3.4 | 1.61293 / 37 | element 2 |
| 4 | -90.646 | 3.6 | air |  |
| 5 | -52.98 | 1.6 | 1.883 / 40.8 | element 3 |
| 6 | 53.109 | 1.94 | air |  |
| 7 | 58.07 | 3.5 | 1.84666 / 23.9 | element 4 |
| 8 | -242.392 | d8 | air |  |
| 9 | 73.27 | 1.2 | 1.84666 / 23.9 | element 5 |
| 10 | 25.588 | 4.65 | 1.6516 / 58.5 | element 6 |
| 11 | -47.628 | 0.15 | air |  |
| 12 | 26.836 | 3.14 | 1.6516 / 58.5 | element 7 |
| 13 | 130.997 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | -60.366 | 1.1 | 1.816 / 46.6 | element 8 |
| 16 | 51.294 | 2.15 | air |  |
| 17 | -37.359 | 1.1 | 1.6968 / 55.5 | element 9 |
| 18 | 27.938 | 4.1 | 1.80518 / 25.4 | element 10 |
| 19 | -55.566 | d19 | air |  |
| 20 | 85.181 | 3 | 1.51633 / 64.1 | element 11 |
| 21 | -110.775 | 0.91 | air |  |
| 22 | 68.527 | 2 | 1.76182 / 26.5 | element 12 |
| 23 | 37.21 | 1.93 | air |  |
| 24 | 1093.805 | 3.8 | 1.6968 / 55.5 | element 13 |
| 25 | -37.162 | 0.2 | air |  |
| 26 | 464.036 | 7.5 | 1.6516 / 58.5 | element 14 |
| 27 | -18.493 | 1.4 | 1.84666 / 23.9 | element 15 |
| 28 | -55.992 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.892E-06 | -4.947E-10 | 3.788E-13 | 3.3853E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 27.2 | mm | 0.109 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 34 | mm | 0.136 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US005000550_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to these angles.
