# Camera lens, 4 elements, 100 mm, f/1.9

- lens: US2170428A/example-1
- source: US2170428A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.9
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four-lens photo-objective". It has 4 elements with spherical surfaces
only. The focal length is 100 mm at f/1.9, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.4 | 7.7 | 1.6138 / 56.3 | element 1 |
| 2 | -500 | 0.5 | air |  |
| 3 | 44.5 | 19 | 1.6138 / 56.3 | element 2 |
| 4 | 70 | 4.5 | air |  |
| 5 | -135 | 2 | 1.7174 / 29.5 | element 3, stop |
| 6 | 34.3 | 19 | air |  |
| 7 | 146 | 8 | 1.6138 / 56.3 | element 4 |
| 8 | -46.8 | 63.2102 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02170428-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
