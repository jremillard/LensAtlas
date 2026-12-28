# Wide-angle lens, 16 elements, 11.475 mm, f/4.01

- lens: US20190086648A1/embodiment-2
- source: US20190086648A1
- example: Embodiment 2 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.475
- f_number: 4.01
- half_field_deg: 62.89
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TH Swiss AG from the patent "WIDE ANGLE LENS ASSEMBLY AND CAMERA OBJECTIVE". It
has 16 elements and 4 aspheric surfaces. The focal length is 11.475 mm at f/4.01, with a half field
of 62.89 degrees.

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
- Half field: 62.888 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.085 | 4.5 | 1.5168 / 64.2 | element 1 |
| 2 | 35.751 | 1.98 | air |  |
| 3 | 37.644 | 4 | 1.84666 / 23.78 | element 2 |
| 4 | 25.4 | 10.31 | air |  |
| 5 | 50.872 | 4.5 | 1.5168 / 64.2 | element 3 |
| 6 | 21.453 | 1.08 | air |  |
| 7 | 22.8 | 3 | 1.689 / 52.8 | element 4 |
| 8 | 10.381 | 15.15 | air | conic |
| 9 | 38.762 | 3 | 1.689 / 52.8 | element 5, asphere |
| 10 | 22.614 | 4.51 | air | asphere |
| 11 | 22.404 | 5 | 1.5927 / 35.45 | element 6 |
| 12 | -10.328 | 1.5 | 1.7725 / 49.62 | element 7 |
| 13 | 23.944 | 3.4 | 1.71736 / 29.5 | element 8 |
| 14 | -124.212 | 2 | air |  |
| 15 | infinity | 4.13851 | air | stop |
| 16 | 54.249 | 1.5 | 1.90366 / 31.31 | element 9 |
| 17 | 11.817 | 5.3 | 1.71736 / 29.5 | element 10 |
| 18 | -12.523 | 1.5 | 1.90366 / 31.31 | element 11 |
| 19 | infinity | 0.1 | air |  |
| 20 | 31.365 | 5.9 | 1.689 / 52.8 | element 12, asphere |
| 21 | -14.263 | 0.18 | air | asphere |
| 22 | -43.893 | 1.6 | 1.90366 / 31.31 | element 13 |
| 23 | 26.242 | 5.4 | 1.43875 / 94.96 | element 14 |
| 24 | -235.496 | 0.1 | air |  |
| 25 | 53.239 | 1.6 | 1.90366 / 31.31 | element 15 |
| 26 | 24.371 | 10.6 | 1.4565 / 90.27 | element 16 |
| 27 | -20.31 | 38.01266 | air |  |
| 28 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.5035 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.16357 | 0 | 0 | 0 | 0 |
| 9 | 2.91586 | -6.96482E-05 | 1.07311E-06 | -5.11962E-09 | 5.49903E-12 |
| 10 | 0.055 | -5.63447E-05 | 1.17687E-06 | -6.04906E-09 | -3.52658E-11 |
| 20 | 2.76265 | -2.69072E-05 | 2.03146E-07 | -2.62322E-09 | 7.12078E-12 |
| 21 | -2.67095 | -5.35187E-05 | 2.89171E-07 | -9.97322E-10 | -4.96553E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.4752 | mm | 0.0459 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20190086648_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d15 = 4.13851, 1.81749; d27 = 38.01266, 40.33367.
