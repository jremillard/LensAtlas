# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US2186622A/example-1
- source: US2186622A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Lens system". It has 5 elements with spherical surfaces only. The
focal length is 100 mm at f/2.8, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.4 | 4.25 | 1.6203 / 60.3 | element 1 |
| 2 | 115.16 | 0.21 | air |  |
| 3 | 27.57 | 11.25 | 1.6883 / 31.2 | element 2 |
| 4 | -97.07 | 1.59 | 1.762 / 26.5 | element 3 |
| 5 | 21.23 | 9.76 | air |  |
| 6 | -127.46 | 2.12 | 1.5112 / 50.8 | element 4, stop |
| 7 | 35.04 | 14.33 | 1.6664 / 48.6 | element 5 |
| 8 | -73.21 | 65.4133 | air | to the image |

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
  `US02186622-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 98.884. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 98.8843). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
