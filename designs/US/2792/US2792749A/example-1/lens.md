# Camera lens, 6 elements, 94 mm, f/4

- lens: US2792749A/example-1
- source: US2792749A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 94
- f_number: 4
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Wide angle anastigmatic objective comprising two negative inner
meniscus components between two outer positive meniscus components". It has 6 elements with
spherical surfaces only. The focal length is 94 mm at f/4, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 8.1 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.6 | 12 | 1.691 / 54.8 | element 1 |
| 2 | infinity | 2.83 | 1.6676 / 41.9 | element 2 |
| 3 | 44 | 0.02 | air |  |
| 4 | 19.39 | 1.5 | 1.7847 / 25.7 | element 3 |
| 5 | 15.2 | 16.2 | air |  |
| 6 | -15.2 | 1.5 | 1.7847 / 25.7 | element 4 |
| 7 | -19.39 | 0.02 | air |  |
| 8 | -54.8 | 2.83 | 1.6676 / 41.9 | element 5 |
| 9 | infinity | 12 | 1.691 / 54.8 | element 6 |
| 10 | -28.4 | 64.4496 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 94 | mm | 0.376 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02792749-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 94.481. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 94.4806). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
