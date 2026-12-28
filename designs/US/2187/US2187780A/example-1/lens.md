# Camera lens, 4 elements, 100 mm

- lens: US2187780A/example-1
- source: US2187780A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Lens system". It has 4 elements with spherical surfaces only. The
focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75 | 33 | 1.5182 / 59 | element 1 |
| 2 | -60 | 2 | 1.74 / 28.2 | element 2 |
| 3 | -273.871 | 42.328 | air |  |
| 4 | 70.808 | 30 | 1.6031 / 60.7 | element 3, stop |
| 5 | -77.496 | 10.994 | air |  |
| 6 | -36.592 | 2 | 1.6034 / 38 | element 4 |
| 7 | 643.627 | 21.2958 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02187780-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 99.115. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 99.1152). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
