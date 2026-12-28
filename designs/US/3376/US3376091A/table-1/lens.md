# Wide-angle lens, 8 elements, 100 mm, f/5.6

- lens: US3376091A/table-1
- source: US3376091A
- example: Table 1, page 3 of the PDF
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens from the patent "Compact wide-angle camera objective". It has 8 elements with
spherical surfaces only. The focal length is 100 mm at f/5.6, with a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 1.48 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 122.75 | 7.04 | 1.4645 / 65.8 | element 1 |
| 2 | 25.49 | 14.65 | air |  |
| 3 | 34.89 | 13 | 1.717 / 47.9 | element 2 |
| 4 | 20.9 | 16.48 | 1.61405 / 55.1 | element 3 |
| 5 | -21.48 | 1.48 | 1.56138 / 45.3 | element 4 |
| 6 | 360.27 | 2.96 | air |  |
| 7 | -1052.61 | 1.48 | 1.56883 / 56 | element 5 |
| 8 | 23.84 | 14.27 | 1.61375 / 56.3 | element 6 |
| 9 | -16.29 | 12.89 | 1.70181 / 41.1 | element 7 |
| 10 | -34.74 | 12.04 | air |  |
| 11 | -25.98 | 4.27 | 1.52015 / 63.6 | element 8 |
| 12 | -128.32 | 68.46 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table 1 |
| bf | paraxial focus from the last surface of the table |  | 68.46 | mm | 0.274 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003376091_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 67.8273). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
