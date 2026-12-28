# Camera lens, 8 elements, 51.5 mm, f/1.45

- lens: US20140071331A1/embodiment-4
- source: US20140071331A1
- example: Embodiment 4 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.5
- f_number: 1.45
- half_field_deg: 23.39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SONY CORPORATION from the patent "IMAGING LENS AND IMAGING APPARATUS". It has 8
elements and 2 aspheric surfaces. The focal length is 51.5 mm at f/1.45, with a half field of 23.39
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.388 | 6.04 | 1.834805 / 42.7 | element 1 |
| 2 | -214.645 | 0.37 | air |  |
| 3 | -156.603 | 1.3 | 1.592703 / 35.5 | element 2 |
| 4 | 35 | 3 | air |  |
| 5 | 28.547 | 7.17 | 1.851348 / 40.1 | element 3, asphere |
| 6 | -503.384 | 1.2 | 1.61293 / 37 | element 4 |
| 7 | 25.007 | 14.509 | air |  |
| 8 | infinity | 6.333 | air | stop |
| 9 | -21.841 | 2.8 | 1.64769 / 33.8 | element 5 |
| 10 | 30.673 | 7.94 | 1.883 / 40.8 | element 6 |
| 11 | -47.908 | 0.2 | air |  |
| 12 | 247.339 | 2.13 | 1.69895 / 30.1 | element 7 |
| 13 | 38.671 | 7 | 1.768015 / 49.2 | element 8 |
| 14 | -50.305 | 36.098 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.05E-06 | -6.57E-10 | -1.73E-12 | 4.21E-15 |
| 14 | -1.6554 | 5.1E-06 | -9.77E-10 | 2.06E-11 | -8.11E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.5 | mm | 0.206 | printed | the lens table of Embodiment 4 |
| bf | paraxial focus from the last surface of the table |  | 36.098 | mm | 0.144 | printed | the lens table of Embodiment 4 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20140071331_Example04P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
