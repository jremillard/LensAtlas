# Camera lens, 9 elements, -71.77 mm

- lens: US20180095255A1/embodiment-5
- source: US20180095255A1
- example: Embodiment 5 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -71.77
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "CONVERSION LENS, AND IMAGING OPTICAL SYSTEM AND OPTICAL APPARATUS
INCLUDING CONVERSION LENS". It has 9 elements with spherical surfaces only. The focal length is
-71.77 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.109 | 1 | 1.816 / 46.62 | element 1 |
| 2 | 20.128 | 10.04 | 1.54814 / 45.79 | element 2 |
| 3 | -45.667 | 1.62 | air |  |
| 4 | -47.041 | 1 | 1.755 / 52.32 | element 3 |
| 5 | 24.452 | 6.39 | 1.66565 / 35.64 | element 4 |
| 6 | -61.41 | 12.01 | air |  |
| 7 | -50.454 | 1.4 | 2.00069 / 25.46 | element 5 |
| 8 | 104.651 | 8.89 | 1.6546 / 37.95 | element 6 |
| 9 | -24.422 | 0.25 | air |  |
| 10 | -38.12 | 1.2 | 1.59282 / 68.63 | element 7 |
| 11 | 53.263 | 0.25 | air |  |
| 12 | 38.981 | 10.44 | 1.48749 / 70.23 | element 8 |
| 13 | -30.52 | 1.7 | 1.59282 / 68.63 | element 9 |
| 14 | -455.01 | -98.1668 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -71.77 | mm | 0.287 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20180095255_Example05P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are for this converter together with a main lens, so their half
  angle is not used.
- Aperture: the plots of the patent are for this converter together with a main lens, so their
  F-number is not used.
