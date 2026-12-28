# Camera lens, 6 elements, 100 mm

- lens: US2475938A/example-1
- source: US2475938A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four-component objective for microcopying cameras". It has 6 elements
with spherical surfaces only. The focal length is 100 mm, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 2.9 behind surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56 | 6.9 | 1.744 / 45.8 | element 1 |
| 2 | 267 | 0.2 | air |  |
| 3 | 40.8 | 4.9 | 1.617 / 55 | element 2 |
| 4 | 58.3 | 3.3 | 1.617 / 36.6 | element 3 |
| 5 | 25.8 | 5.9 | air |  |
| 6 | -24.2 | 3.3 | 1.617 / 36.6 | element 4 |
| 7 | 72.5 | 4.9 | 1.617 / 55 | element 5 |
| 8 | -40 | 0.2 | air |  |
| 9 | -114 | 6.9 | 1.744 / 45.8 | element 6 |
| 10 | -39 | 89 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 89 | mm | 0.356 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02475938-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 100.67. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.67), `bf`
  (calculated 89.5927). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
