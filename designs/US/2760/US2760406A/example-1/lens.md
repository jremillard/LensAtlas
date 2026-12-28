# Camera lens, 4 elements, 100 mm, f/2

- lens: US2760406A/example-1
- source: US2760406A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Three component photographic objective". It has 4 elements with
spherical surfaces only. The focal length is 100 mm at f/2, with a half field of 14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 9.3 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.567 | 14 | 1.691 / 54.8 | element 1 |
| 2 | 434.01 | 11 | air |  |
| 3 | -100 | 5 | 1.64831 / 33.8 | element 2 |
| 4 | 27.384 | 11.3 | air |  |
| 5 | 77.179 | 24 | 1.691 / 54.8 | element 3 |
| 6 | -23.714 | 5 | 1.60729 / 49.2 | element 4 |
| 7 | -69.783 | 69.0185 | air | to the image |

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
  `US02760406-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 100.89. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.895). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
