# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US2968221A/example-1
- source: US2968221A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic five-element lenses of the modified gauss type". It has
5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a half field of
27.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 9.4 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.8 | 5.5 | 1.6668 / 33.1 | element 1 |
| 2 | 83 | 0.12 | air |  |
| 3 | 30.6 | 9.8 | 1.6935 / 53.5 | element 2 |
| 4 | 109.2 | 2.1 | 1.6889 / 31.1 | element 3 |
| 5 | 19.8 | 19.4 | air |  |
| 6 | -18.3 | 2.4 | 1.7283 / 28.3 | element 4 |
| 7 | -24.3 | 0.12 | air |  |
| 8 | -123 | 7.8 | 1.6204 / 60.3 | element 5 |
| 9 | -28 | 78.3744 | air | to the image |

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
  `US02968221-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 100.76. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: index of surface 1: 1.6668 here, 1.6727 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.762). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
