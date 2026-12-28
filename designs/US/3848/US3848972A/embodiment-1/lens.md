# Camera lens, 6 elements, 84.992 mm

- lens: US3848972A/embodiment-1
- source: US3848972A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.992
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "LARGE-APERTURE TELEPHOTO LENS". It has 6
elements with spherical surfaces only. The focal length is 84.992 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 7.5 behind surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.415 | 6.24 | 1.651 / 56.15 | element 1 |
| 2 | 382.376 | 0.15 | air |  |
| 3 | 29.457 | 1.8 | 1.60311 / 60.7 | element 2 |
| 4 | 19.612 | 8.87 | 1.691 / 54.84 | element 3 |
| 5 | 53.405 | 3.6 | air |  |
| 6 | 119.915 | 1.4 | 1.80518 / 25.43 | element 4 |
| 7 | 18.538 | 17.5 | air |  |
| 8 | 125.044 | 7.6 | 1.697 / 48.51 | element 5 |
| 9 | -17.176 | 0.9 | 1.62299 / 58.14 | element 6 |
| 10 | -122.866 | 42.3274 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.992 | mm | 0.34 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003848972_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
