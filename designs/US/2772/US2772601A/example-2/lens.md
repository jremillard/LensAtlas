# Camera lens, 6 elements, 100 mm, f/3.5

- lens: US2772601A/example-2
- source: US2772601A
- example: Example 2, page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Wide angle photographic objective comprising three air spaced
components". It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/3.5,
with a half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 7 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.79 | 9 | 1.717 / 48 | element 1 |
| 2 | 583.3 | 2.5 | 1.50137 / 56.6 | element 2 |
| 3 | 28.97 | 18.36 | air |  |
| 4 | 49.5 | 10 | 1.72019 / 50.2 | element 3 |
| 5 | infinity | 21.4 | 1.5927 / 35.4 | element 4 |
| 6 | 41.2 | 8 | air |  |
| 7 | -490 | 2.5 | 1.57501 / 41.3 | element 5 |
| 8 | 37 | 12.1 | 1.6425 / 58.1 | element 6 |
| 9 | -45.55 | 96.6645 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02772601-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 100.54. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.545). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
