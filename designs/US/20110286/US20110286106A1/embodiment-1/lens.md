# Zoom lens, 19 elements, 18.467 to 193.797 mm, f/3.58 to 6.47

- lens: US20110286106A1/embodiment-1
- source: US20110286106A1
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.467 to 193.797
- f_number: 3.58 to 6.47
- half_field_deg: 39.23 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "ENHANCED VARIABLE POWER ZOOM LENS". It has 19 elements and 5 aspheric
surfaces. The focal length is 18.467 to 193.797 mm at f/3.58 to 6.47, with a half field of 39.23 to
4.1 degrees. The table gives 3 positions.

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
- Field: image heights up to 14.2.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d25 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.4671 | 3.58 | 39.235 | 1 | 25.4255 | 1.4 | 9.5946 | 18.3076 |
| 2 | 69.9995 | 5.6 | not given | 34.0712 | 6.345 | 4.7187 | 6.2759 | 40.0562 |
| 3 | 193.7966 | 6.47 | 4.1 | 64.3105 | 1.7 | 1.4999 | 9.4947 | 53.5093 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.6286 | 1.5 | 1.90366 / 31.31 | element 1 |
| 2 | 72.7778 | 7.2029 | 1.497 / 81.61 | element 2 |
| 3 | -395.7178 | 0.2 | air |  |
| 4 | 61.5306 | 5.5571 | 1.618 / 63.39 | element 3 |
| 5 | 221.7716 | d5 | air |  |
| 6 | 90.6266 | 0.2 | 1.5146 / 49.96 | element 4, asphere |
| 7 | 60.6266 | 1.2 | 1.90366 / 31.31 | element 5 |
| 8 | 13.8208 | 7.5749 | air |  |
| 9 | -21.7485 | 0.9 | 1.83481 / 42.72 | element 6 |
| 10 | 240.9339 | 0.2 | air |  |
| 11 | 52.229 | 3.5618 | 1.92286 / 20.88 | element 7 |
| 12 | -28.3941 | 1.5245 | air |  |
| 13 | -17.839 | 0.8 | 1.83481 / 42.72 | element 8 |
| 14 | -33 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 18.4782 | 4.0353 | 1.61881 / 63.85 | element 9, asphere |
| 17 | -48.5651 | 0.7167 | air | asphere |
| 18 | 41.8835 | 0.9 | 1.7725 / 49.62 | element 10 |
| 19 | 22.8773 | 2.9125 | air |  |
| 20 | 33.2873 | 3.3 | 1.59201 / 67.02 | element 11, asphere |
| 21 | -25.5242 | 0.8 | 1.84666 / 23.78 | element 12 |
| 22 | -41.3225 | 0.526 | air |  |
| 23 | 265.5713 | 0.8 | 1.90366 / 31.31 | element 13 |
| 24 | 14.7745 | 4.4219 | 1.51742 / 52.15 | element 14 |
| 25 | -21.3443 | d25 | air |  |
| 26 | -1799.6857 | 2.2 | 1.72825 / 28.32 | element 15 |
| 27 | -20.2692 | 0.7 | 1.6968 / 55.46 | element 16 |
| 28 | 16.8599 | 0.25 | 1.5146 / 49.96 | element 17 |
| 29 | 18.1394 | d29 | air | asphere |
| 30 | 24.6924 | 4.7278 | 1.48749 / 70.44 | element 18 |
| 31 | -34.7332 | 0.5818 | air |  |
| 32 | -25.1727 | 1 | 1.83481 / 42.72 | element 19 |
| 33 | -195.8334 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.00246E-05 | -4.07575E-08 | 1.35108E-10 | 2.54007E-13 |
| 16 | -1.6765 | 1.73663E-05 | -1.78587E-09 | 1.55565E-09 | 5.28154E-12 |
| 17 | 0 | 4.00586E-05 | -8.5783E-08 | 2.49011E-09 | -1.89872E-13 |
| 20 | 0 | -1.59299E-05 | 4.84995E-08 | -1.30605E-09 | 9.03492E-12 |
| 29 | 0 | -2.10416E-05 | 1.08897E-07 | -6.5254E-09 | 5.298E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4671 | mm | 0.0739 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 18.3076 | mm | 0.0732 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 69.9995 | mm | 0.28 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.0562 | mm | 0.16 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 193.7966 | mm | 0.775 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.5093 | mm | 0.214 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20110286106_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with these F-numbers.
