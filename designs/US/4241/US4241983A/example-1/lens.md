# Telephoto lens, 6 elements, 100 mm

- lens: US4241983A/example-1
- source: US4241983A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 2.48
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Telephoto lens". It has 6 elements with
spherical surfaces only. The focal length is 100 mm, with a half field of 2.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 9.33 behind surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 2.48 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.936 | 3.7 | 1.43387 / 95.1 | element 1 |
| 2 | -38.78 | 3.13 | air |  |
| 3 | -32.562 | 1.1 | 1.7859 / 44.2 | element 2 |
| 4 | -202.835 | 3.92 | air |  |
| 5 | 38.098 | 2.6 | 1.497 / 81.6 | element 3 |
| 6 | -82.648 | 17.33 | air |  |
| 7 | 10.555 | 1 | 1.58913 / 61.1 | element 4 |
| 8 | 9.509 | 2.54 | air |  |
| 9 | 44.376 | 1.1 | 1.7552 / 27.5 | element 5 |
| 10 | 286.858 | 0.6 | 1.713 / 53.9 | element 6 |
| 11 | 21.058 | 45.7268 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004241983_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The text prints the Abbe number of surface 5 as 8.16. It is 81.6 (glass FK01).
- The Zemax file is 5 times as large as the lens in the patent.
