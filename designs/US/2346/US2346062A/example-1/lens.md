# Camera lens, 4 elements, 100 mm, f/8

- lens: US2346062A/example-1
- source: US2346062A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Lens". It has 4 elements with spherical surfaces only. The focal
length is 100 mm at f/8, with a half field of 21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 3. The lens table prints only the whole space. The Zemax file has the
  stop 13.8 behind surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.7 | 11.1 | 1.744 / 45.8 | element 1 |
| 2 | infinity | 7.4 | 1.649 / 33.8 | element 2 |
| 3 | 101.2 | 27.8 | air |  |
| 4 | -101.2 | 7.4 | 1.649 / 33.8 | element 3 |
| 5 | infinity | 11.1 | 1.744 / 45.8 | element 4 |
| 6 | -62.7 | 68.7712 | air | to the image |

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
  `US02346062-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 101.58. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 101.579). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
