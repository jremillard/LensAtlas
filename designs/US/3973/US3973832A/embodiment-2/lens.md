# Camera lens, 7 elements, 1 mm

- lens: US3973832A/embodiment-2
- source: US3973832A
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Retro-focus type wide angle lens
system". It has 7 elements with spherical surfaces only. The focal length is 1 mm, with a half field
of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.05656 behind surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9483 | 0.08 | 1.6214 / 61.3 | element 1 |
| 2 | 0.5452 | 0.17 | air |  |
| 3 | 1.263 | 0.065 | 1.6204 / 60.3 | element 2 |
| 4 | 0.5736 | 0.4145 | air |  |
| 5 | 0.9542 | 0.31 | 1.717 / 47.9 | element 3 |
| 6 | -1.8101 | 0.1401 | air |  |
| 7 | -5.2127 | 0.0767 | 1.744 / 44.9 | element 4 |
| 8 | -1.1791 | 0.0984 | air |  |
| 9 | -0.6112 | 0.1467 | 1.7552 / 27.6 | element 5 |
| 10 | 1.7625 | 0.0304 | air |  |
| 11 | -2.1584 | 0.085 | 1.72 / 50.3 | element 6 |
| 12 | -0.5814 | 0.0032 | air |  |
| 13 | 9.2635 | 0.07 | 1.6214 / 61.3 | element 7 |
| 14 | -1.82 | 1.31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 2 |
| bf | paraxial focus from the last surface of the table |  | 1.31 | mm | 0.006 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003973832_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 28 times as large as the lens in the patent.
