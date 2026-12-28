# Camera lens, 6 elements, 100 mm, f/1.8

- lens: US2641966A/example-1
- source: US2641966A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four-member photographic objective". It has 6 elements with spherical
surfaces only. The focal length is 100 mm at f/1.8, with a half field of 27.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 10 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.98 | 8.95 | 1.622 / 53.1 | element 1 |
| 2 | 316.79 | 0.2 | air |  |
| 3 | 35.88 | 12.75 | 1.622 / 53.1 | element 2 |
| 4 | infinity | 2 | 1.596 / 32.9 | element 3 |
| 5 | 23.91 | 20 | air |  |
| 6 | -26.92 | 2 | 1.667 / 33.1 | element 4 |
| 7 | -140.26 | 12.15 | 1.617 / 54 | element 5 |
| 8 | -35.88 | 0.2 | air |  |
| 9 | 1040.58 | 7.55 | 1.613 / 58.6 | element 6 |
| 10 | -57.43 | 73.6919 | air | to the image |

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
  `US02641966-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.622 here, 1.62041 there; index of
  surface 3: 1.622 here, 1.62041 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.436). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
