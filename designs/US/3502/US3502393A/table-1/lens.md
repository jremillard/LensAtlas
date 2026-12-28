# Camera lens, 6 elements, 100 mm, f/4

- lens: US3502393A/table-1
- source: US3502393A
- example: Table 1, page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "LENS SYSTEM WITH LARGE TELEPHOTO RATIO". It has 6 elements with
spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 4.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 10 behind surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.547 | 3.5 | 1.51633 / 64.1 | element 1 |
| 2 | -400.409 | 1.5 | air |  |
| 3 | -78.028 | 1 | 1.76182 / 26.5 | element 2 |
| 4 | 219.828 | 1.5 | air |  |
| 5 | 28.091 | 3.2 | 1.51276 / 59.76 | element 3 |
| 6 | 174.583 | 20 | air |  |
| 7 | 203.294 | 2 | 1.53256 / 46 | element 4 |
| 8 | -80.194 | 10.5 | air |  |
| 9 | -16.25 | 1.2 | 1.5927 / 35.8 | element 5 |
| 10 | -9.85 | 0.8 | 1.67 / 57.3 | element 6 |
| 11 | -146.469 | 28.9661 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003502393_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
