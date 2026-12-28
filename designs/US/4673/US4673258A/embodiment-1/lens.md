# Camera lens, 8 elements, 102.5 mm

- lens: US4673258A/embodiment-1
- source: US4673258A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 102.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Ultra compact zoom lens system".
It has 8 elements with spherical surfaces only. The focal length is 102.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 36.47 behind surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.096 | 2.2 | 1.80518 / 25.43 | element 1 |
| 2 | 44.325 | 1.3 | air |  |
| 3 | 46.36 | 6.1 | 1.62041 / 60.29 | element 2 |
| 4 | 798.824 | 3.5 | air |  |
| 5 | -85.141 | 1.5 | 1.713 / 53.93 | element 3 |
| 6 | 88.239 | 2 | 1.80518 / 25.43 | element 4 |
| 7 | 617.791 | 38.069 | air |  |
| 8 | 55.51 | 1.6 | 1.84666 / 23.83 | element 5 |
| 9 | 28.939 | 1.1 | air |  |
| 10 | 32.136 | 4.5 | 1.72 / 52.14 | element 6 |
| 11 | -82.898 | 31.132 | air |  |
| 12 | 220.759 | 4 | 1.67339 / 29.25 | element 7 |
| 13 | -30.975 | 1.5 | 1.744 / 44.93 | element 8 |
| 14 | 41.862 | 38.5922 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 102.5 | mm | 0.41 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004673258_Example01P.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
