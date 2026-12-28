# Telephoto lens, 16 elements, 391.93 mm, f/4.12

- lens: US7057831B2/embodiment-1
- source: US7057831B2
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 391.93
- f_number: 4.12
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system". It has 16 elements and
one aspheric surface. The focal length is 391.93 mm at f/4.12, with a half field of 3.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.617 | 9.71 | 1.86723 / 42.2 | element 1 |
| 2 | 661.755 | 0.2 | 1.57159 / 13.5 | element 2 |
| 3 | 406.479 | 6.11 | 1.487 / 70.4 | element 3, asphere |
| 4 | -661.862 | 0.15 | air |  |
| 5 | 79.912 | 10.07 | 1.487 / 70.4 | element 4 |
| 6 | 249.946 | 5.36 | air |  |
| 7 | -3949.515 | 4 | 1.86922 / 30.5 | element 5 |
| 8 | 111.753 | 0.15 | air |  |
| 9 | 62.093 | 10.24 | 1.487 / 70.4 | element 6 |
| 10 | 226.601 | 3.77 | air |  |
| 11 | 52.863 | 5.3 | 1.88015 / 37.1 | element 7 |
| 12 | 37.793 | 22.65 | air |  |
| 13 | 219.518 | 1.8 | 1.43384 / 95.1 | element 8 |
| 14 | 73.014 | 27.79 | air |  |
| 15 | infinity | 12.76 | air | stop |
| 16 | 91.128 | 1.3 | 1.85 / 23 | element 9 |
| 17 | 28.601 | 4.87 | 1.56522 / 42.2 | element 10 |
| 18 | -374.421 | 0.3 | air |  |
| 19 | 74.227 | 4.34 | 1.80488 / 24.2 | element 11 |
| 20 | -53.74 | 1.3 | 1.885 / 41 | element 12 |
| 21 | 37.108 | 3.12 | air |  |
| 22 | -85.901 | 1.3 | 1.85887 / 42.7 | element 13 |
| 23 | 115.41 | 1.6 | air |  |
| 24 | 85.205 | 5.77 | 1.68713 / 29.3 | element 14 |
| 25 | -31.635 | 1.4 | 1.885 / 41 | element 15 |
| 26 | -168.381 | 20.24 | air |  |
| 27 | 108.004 | 6.92 | 1.502 / 61.5 | element 16 |
| 28 | -72.792 | 1 | air |  |
| 29 | infinity | 2 | 1.51633 / 64.1 |  |
| 30 | infinity | 62.3311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.717293 | -6.524983E-09 | -6.404411E-13 | 6.251491E-17 | 1.220879E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 391.93 | mm | 1.57 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07057831-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The formula for the aspheric surfaces is a picture, so the text does not show it. The conic
  constant is read the usual way, 0 for a sphere.
- The Zemax file differs from the patent: index of surface 2: 1.57159 here, 1.51759 there.
