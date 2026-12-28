# Telephoto lens, 7 elements, 100 mm

- lens: US4483597A/embodiment-1
- source: US4483597A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 5.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Large aperture ratio telephoto lens
system". It has 7 elements with spherical surfaces only. The focal length is 100 mm, with a half
field of 5.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 23.5 behind surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 5.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.7017 | 6.4 | 1.497 / 81.61 | element 1 |
| 2 | -886.0035 | 0.7132 | air |  |
| 3 | 68.5465 | 3.2 | 1.71736 / 29.51 | element 2 |
| 4 | 42.7293 | 0.4 | air |  |
| 5 | 42.4331 | 8 | 1.497 / 81.61 | element 3 |
| 6 | 123.1902 | 0.7901 | air |  |
| 7 | 36.4921 | 5.2 | 1.61405 / 54.95 | element 4 |
| 8 | 67.8212 | 27.2 | air |  |
| 9 | 275.6826 | 2.4 | 1.68893 / 31.08 | element 5 |
| 10 | 18.6995 | 8.6188 | air |  |
| 11 | -28.3202 | 2.0101 | 1.6935 / 53.23 | element 6 |
| 12 | -43.8107 | 2 | air |  |
| 13 | 55.8572 | 3.2 | 1.79952 / 42.24 | element 7 |
| 14 | -50.934 | 36.7998 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04483597-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file is 2 times as large as the lens in the patent.
