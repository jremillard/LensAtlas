# Camera lens, 7 elements, -115.76 mm

- lens: US20180095255A1/embodiment-2
- source: US20180095255A1
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -115.76
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "CONVERSION LENS, AND IMAGING OPTICAL SYSTEM AND OPTICAL APPARATUS
INCLUDING CONVERSION LENS". It has 7 elements with spherical surfaces only. The focal length is
-115.76 mm.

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
| 1 | 209.265 | 1.35 | 1.883 / 40.76 | element 1 |
| 2 | 44.272 | 5.67 | 1.5927 / 35.31 | element 2 |
| 3 | -71.835 | 4.54 | air |  |
| 4 | -89.518 | 1.45 | 1.741 / 52.64 | element 3 |
| 5 | 41.92 | 7.93 | 1.6134 / 44.27 | element 4 |
| 6 | -34.914 | 1.8 | 1.816 / 46.62 | element 5 |
| 7 | 140.73 | 0.61 | air |  |
| 8 | 55.318 | 5.83 | 1.72439 / 32.05 | element 6 |
| 9 | -258.601 | 1.6 | 1.95906 / 17.47 | element 7 |
| 10 | 231.783 | -120.5303 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -115.76 | mm | 0.463 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20180095255_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- Field: the plots of the patent are for this converter together with a main lens, so their half
  angle is not used.
- Aperture: the plots of the patent are for this converter together with a main lens, so their
  F-number is not used.
