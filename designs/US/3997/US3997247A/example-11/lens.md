# Camera lens, 8 elements, 1 mm, f/5.6

- lens: US3997247A/example-11
- source: US3997247A
- example: Example 11, page 13 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "Unsymmetrical wide angle lens". It has 8
elements with spherical surfaces only. The focal length is 1 mm at f/5.6, with a half field of 31.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.05063 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.76434 | 0.128618 | 1.64769 / 33.86 | element 1 |
| 2 | 0.73737 | 0.257982 | air |  |
| 3 | 2.52384 | 0.04478 | 1.51454 / 54.68 | element 2 |
| 4 | 0.59413 | 0.77295 | air |  |
| 5 | 0.7268 | 0.446554 | 1.71736 / 29.52 | element 3 |
| 6 | 0.28117 | 0.114189 | 1.713 / 53.85 | element 4 |
| 7 | -1.45017 | 0.075628 | air |  |
| 8 | -0.8333 | 0.039307 | 1.54883 / 45.43 | element 5 |
| 9 | 0.27124 | 0.183846 | 1.61772 / 49.78 | element 6 |
| 10 | -0.23152 | 0.246538 | 1.713 / 53.85 | element 7 |
| 11 | -0.70115 | 0.297288 | air |  |
| 12 | -0.36167 | 0.137325 | 1.4645 / 65.7 | element 8 |
| 13 | -0.85768 | 0.35027 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 11 |
| bf | paraxial focus from the last surface of the table |  | 0.35027 | mm | 0.006 | printed | the lens table of Example 11 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 13 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003997247_Example11P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
