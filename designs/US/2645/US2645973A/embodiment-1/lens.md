# Camera lens, 7 elements, 1 mm, f/1.5

- lens: US2645973A/embodiment-1
- source: US2645973A
- example: Embodiment 1, page 3 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.5
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "High aperture four component objective of the gauss type". It has 7
elements with spherical surfaces only. The focal length is 1 mm at f/1.5, with a half field of 15
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.1071 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.822 | 0.105 | 1.6228 / 56.9 | element 1 |
| 2 | 9.5 | 0.002 | air |  |
| 3 | 0.44 | 0.085 | 1.6385 / 55.5 | element 2 |
| 4 | 0.805 | 0.19 | 1.5163 / 64 | element 3 |
| 5 | -1.85 | 0.02 | 1.6889 / 31.1 | element 4 |
| 6 | 0.252 | 0.19 | air |  |
| 7 | -0.31 | 0.015 | 1.5317 / 48.9 | element 5 |
| 8 | 0.572 | 0.103 | 1.6584 / 50.8 | element 6 |
| 9 | -0.44 | 0.002 | air |  |
| 10 | 1.5 | 0.06 | 1.6385 / 55.5 | element 7 |
| 11 | -0.846 | 0.527 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US002645973_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The site has the same lens a second time: `US02645973-1.zmx`.
