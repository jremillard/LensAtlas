# Wide-angle lens, 4 elements, 3.58 mm, f/2.4

- lens: US7636205B2/example-1
- source: US7636205B2
- example: Example 1, page 3 of the PDF
- type: wide-angle lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.58
- f_number: 2.4
- half_field_deg: 49.85
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Fujinon Corporation from the patent "Wide-angle imaging lens". It has 4
elements with spherical surfaces only. The focal length is 3.58 mm at f/2.4, with a half field of
49.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.36 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.63 | 0.65 | 1.56883 / 56.3 | element 1 |
| 2 | 12.251 | 0.2 | air |  |
| 3 | 5.013 | 1.6 | 1.84666 / 23.8 | element 2 |
| 4 | -75.423 | 0.58 | air |  |
| 5 | -3.071 | 1.82 | 1.83481 / 42.7 | element 3 |
| 6 | -3.001 | 0.15 | air |  |
| 7 | 4.81 | 1.92 | 1.83481 / 42.7 | element 4 |
| 8 | 12.774 | 2.01 | air |  |
| 9 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.1258 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.58 | mm | 0.0143 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US07636205-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 3.6032. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 3.60316). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
