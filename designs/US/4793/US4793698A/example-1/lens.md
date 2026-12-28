# Telephoto lens, 8 elements, 100 mm, f/2.8

- lens: US4793698A/example-1
- source: US4793698A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 9.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kabushiki Kaisha from the patent "Telephoto lens system". It has 8
elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of 9.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 5.247 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.757 | 4.323 | 1.48749 / 70.1 | element 1 |
| 2 | 641.659 | 0.13 | air |  |
| 3 | 32.35 | 4.475 | 1.58913 / 61 | element 2 |
| 4 | 74.003 | 0.13 | air |  |
| 5 | 22.613 | 4.651 | 1.713 / 53.8 | element 3 |
| 6 | 40.543 | 2.077 | air |  |
| 7 | 41.889 | 1.527 | 1.76182 / 27.5 | element 4 |
| 8 | 15.566 | 7.247 | air |  |
| 9 | 66.442 | 1.527 | 1.7725 / 49.6 | element 5 |
| 10 | 20.897 | 2.329 | 1.74077 / 27.8 | element 6 |
| 11 | 30.363 | 10.753 | air |  |
| 12 | -68.557 | 1.527 | 1.51633 / 64.1 | element 7 |
| 13 | -183.222 | 14.075 | air |  |
| 14 | 45.135 | 4.055 | 1.53172 / 48.9 | element 8 |
| 15 | -240.88 | 34.3594 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US004793698_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 1.31 times as large as the lens in the patent.
