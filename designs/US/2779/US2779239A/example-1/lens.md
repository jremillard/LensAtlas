# Camera lens, 6 elements, 1 mm, f/2.8

- lens: US2779239A/example-1
- source: US2779239A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four component high aperture wide angle objective lens". It has 6
elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 36
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.08321 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4329 | 0.047 | 1.6166 / 36.6 | element 1 |
| 2 | 0.2465 | 0.083 | 1.697 / 54.7 | element 2 |
| 3 | 0.824 | 0.002 | air |  |
| 4 | 0.29 | 0.07 | 1.74 / 28.2 | element 3 |
| 5 | 0.2021 | 0.19 | air |  |
| 6 | -0.209 | 0.021 | 1.6889 / 31.1 | element 4 |
| 7 | -0.2671 | 0.001 | air |  |
| 8 | -1.291 | 0.131 | 1.6583 / 57.1 | element 5 |
| 9 | -0.246 | 0.029 | 1.5673 / 42.8 | element 6 |
| 10 | -0.392 | 0.6854 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US002779239_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
