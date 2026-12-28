# Camera lens, 7 elements, 1 mm, f/1.8

- lens: US2854890A/example-1
- source: US2854890A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "High aperture wide angle lens". It has 7 elements with spherical
surfaces only. The focal length is 1 mm at f/1.8, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.1087 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.579 | 0.097 | 1.6584 / 50.8 | element 1 |
| 2 | 1.787 | 0.005 | air |  |
| 3 | 0.369 | 0.079 | 1.6584 / 50.8 | element 2 |
| 4 | 0.573 | 0.032 | 1.6987 / 30.1 | element 3 |
| 5 | 0.267 | 0.23 | air |  |
| 6 | -0.297 | 0.055 | 1.6204 / 60.3 | element 4 |
| 7 | -0.215 | 0.026 | 1.575 / 41.3 | element 5 |
| 8 | -3.299 | 0.069 | 1.6779 / 55.3 | element 6 |
| 9 | -0.422 | 0.001 | air |  |
| 10 | 4.25 | 0.083 | 1.6935 / 53.5 | element 7 |
| 11 | -1.057 | 0.6931 | air | to the image |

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
  `US002854890_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
