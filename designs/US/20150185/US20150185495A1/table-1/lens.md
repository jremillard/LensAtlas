# Zoom lens, 12 elements, 18.11 to 50.92 mm, f/3.62 to 5.72

- lens: US20150185495A1/table-1
- source: US20150185495A1
- example: Table 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.11 to 50.92
- f_number: 3.62 to 5.72
- half_field_deg: 39.75 to 15.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "VARIABLE-MAGNIFICATION OPTICAL SYSTEM, OPTICAL
DEVICE HAVING SAME VARIABLE-MAGNIFICATION OPTICAL SYSTEM, AND METHOD FOR MANUFACTURING
VARIABLE-MAGNIFICATION OPTICAL SYSTEM". It has 12 elements and one aspheric surface. The focal
length is 18.11 to 50.92 mm at f/3.62 to 5.72, with a half field of 39.75 to 15.55 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.11 | 3.62 | 39.75 | 32.88 | 2.87 | 13.06 | 38.5814 |
| 2 | 43.19 | 5.12 | 18.165 | 5.45 | 10.64 | 5.29 | 59.503 |
| 3 | 50.92 | 5.72 | 15.55 | 2.93 | 12.4 | 3.53 | 65.8586 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.44 | 2 | 1.58913 / 61.22 | element 1 |
| 2 | 15.9 | 0.17 | 1.55389 / 38.09 | element 2 |
| 3 | 13.749 | 10 | air | asphere |
| 4 | -284.727 | 1.5 | 1.65844 / 50.84 | element 3 |
| 5 | 39.34 | 2.7 | air |  |
| 6 | 31.807 | 2.8 | 1.84666 / 23.78 | element 4 |
| 7 | 65.687 | d7 | air |  |
| 8 | -169.197 | 2 | 1.61272 / 58.54 | element 5 |
| 9 | -33.549 | 1 | air |  |
| 10 | 18.465 | 0.9 | 1.902 / 25.26 | element 6 |
| 11 | 13.324 | 0.4 | air |  |
| 12 | 13.85 | 3.8 | 1.59319 / 67.9 | element 7 |
| 13 | 205.7 | d13 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | -66.54 | 2.6 | 1.80518 / 25.45 | element 8 |
| 16 | -13.193 | 0.8 | 1.834 / 37.18 | element 9 |
| 17 | 52.452 | d17 | air |  |
| 18 | -110.104 | 2.8 | 1.48749 / 70.31 | element 10 |
| 19 | -17.37 | 0.1 | air |  |
| 20 | 81.55 | 4.2 | 1.5168 / 63.88 | element 11 |
| 21 | -15.015 | 1.3 | 1.834 / 37.18 | element 12 |
| 22 | -54.306 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 2.55993E-05 | 4.63315E-08 | -2.476E-11 | 6.32636E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.11 | mm | 0.0724 | printed | the lens table of Table 1 |
| f_2 | focal length | position 2 | 43.19 | mm | 0.173 | printed | the lens table of Table 1 |
| f_3 | focal length | position 3 | 50.92 | mm | 0.204 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed. K = -1 on
  the conic surface fits better than the printed -2.
- A program found the lens in the text of the patent with the help of the Zemax file
  `US20150185495_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- The patent prints kappa = -1 for surface 3. Its equation has 1 - kappa, but rays focus only if -1
  is K itself, so that is used.
