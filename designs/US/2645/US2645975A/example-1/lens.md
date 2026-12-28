# Camera lens, 6 elements, 1 mm, f/3

- lens: US2645975A/example-1
- source: US2645975A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "High aperture wide angle four component gauss type objective". It has
6 elements with spherical surfaces only. The focal length is 1 mm at f/3, with a half field of 32
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.07051 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6248 | 0.0735 | 1.5891 / 61.2 | element 1 |
| 2 | 2.09 | 0.0197 | air |  |
| 3 | 0.4501 | 0.1428 | 1.6073 / 59.5 | element 2 |
| 4 | -2.3268 | 0.0214 | 1.5785 / 41.7 | element 3 |
| 5 | 0.2975 | 0.1428 | air |  |
| 6 | -0.2907 | 0.0197 | 1.5785 / 41.7 | element 4 |
| 7 | 0.9054 | 0.1025 | 1.6031 / 60.7 | element 5 |
| 8 | -0.3952 | 0.002 | air |  |
| 9 | 3.0986 | 0.0642 | 1.6228 / 56.9 | element 6 |
| 10 | -0.7947 | 0.7018 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US002645975_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 1: 0.0735 here, 0.0637 there.
- The site has the same lens a second time: `US02645975-1.zmx`.
