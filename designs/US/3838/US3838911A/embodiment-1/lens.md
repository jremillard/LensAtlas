# Telephoto lens, 5 elements, 100 mm, f/3.5

- lens: US3838911A/embodiment-1
- source: US3838911A
- example: Embodiment 1 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Optical Co. Ltd. from the patent "TELEPHOTO LENS SYSTEM". It has 5
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of 9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 12.25 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.297 | 4.4 | 1.62041 / 60.2 | element 1 |
| 2 | 355.454 | 4.43 | air |  |
| 3 | 29.103 | 5.19 | 1.48749 / 69.8 | element 2 |
| 4 | infinity | 1.77 | 1.76182 / 26.5 | element 3 |
| 5 | 74.89 | 14.91 | air |  |
| 6 | 79.258 | 1.79 | 1.66998 / 39.3 | element 4 |
| 7 | 17.67 | 14.7 | air |  |
| 8 | 33.946 | 2.52 | 1.80518 / 25.4 | element 5 |
| 9 | 62.394 | 37.4094 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US003838911_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file is 1.35 times as large as the lens in the patent.
