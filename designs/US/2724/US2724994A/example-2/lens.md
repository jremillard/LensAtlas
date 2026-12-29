# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US2724994A/example-2
- source: US2724994A
- example: Example 2, page 3 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective comprising four meniscus shaped air spaced
components". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 6.27 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.341 | 2.624 | 1.69895 / 30.1 | element 1 |
| 2 | 29.212 | 6.998 | 1.69347 / 53.5 | element 2 |
| 3 | 84.733 | 0.125 | air |  |
| 4 | 29.635 | 11.597 | 1.69895 / 30.1 | element 3 |
| 5 | 18.969 | 20.495 | air |  |
| 6 | -17.908 | 2.437 | 1.76182 / 26.5 | element 4 |
| 7 | -23.539 | 0.25 | air |  |
| 8 | -111.38 | 7.536 | 1.62041 / 60.3 | element 5 |
| 9 | -27.577 | 69.6125 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US002724994_Example02P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
