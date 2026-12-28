# Camera lens, 6 elements, 100 mm, f/1.3

- lens: US2158202A/example-1
- source: US2158202A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Lens system". It has 6 elements with spherical surfaces only. The
focal length is 100 mm at f/1.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 3. The lens table prints only the whole space. The Zemax file has the
  stop 38.3 behind surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.2 | 28.5 | 1.5224 / 59.6 | element 1 |
| 2 | -75.1 | 4.75 | 1.6164 / 36.6 | element 2 |
| 3 | -2097 | 76.3 | air |  |
| 4 | 67.3 | 14.6 | 1.5163 / 64 | element 3 |
| 5 | -60.5 | 3.64 | 1.575 / 42.7 | element 4 |
| 6 | 411 | 3.25 | air |  |
| 7 | 85 | 14.6 | 1.5163 / 64 | element 5 |
| 8 | -48.9 | 3.64 | 1.575 / 42.7 | element 6 |
| 9 | -800 | 27.65 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 27.65 | mm | 0.111 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02158202-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 100.53. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.531), `bf`
  (calculated 27.3125). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
