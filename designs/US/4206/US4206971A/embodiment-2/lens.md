# Camera lens, 5 elements, -125.403 mm

- lens: US4206971A/embodiment-2
- source: US4206971A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -125.403
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nippon Kogaku K.K. from the patent "Rear conversion lens". It has 5 elements with
spherical surfaces only. The focal length is -125.403 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.015 | 4 | 1.59507 / 35.6 | element 1 |
| 2 | -100.184 | 2.008 | air |  |
| 3 | -118.42 | 1.8 | 1.79668 / 45.4 | element 2 |
| 4 | 35.5 | 1.8 | air |  |
| 5 | 36.8 | 6 | 1.59507 / 35.6 | element 3 |
| 6 | -5196.816 | 4.575 | air |  |
| 7 | -99.964 | 1.5 | 1.79668 / 45.4 | element 4 |
| 8 | 70.033 | 0.2 | air |  |
| 9 | 53.938 | 9 | 1.51009 / 63.4 | element 5 |
| 10 | -180.939 | -135.4461 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -125.403 | mm | 0.502 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004206971_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
