# Camera lens, 6 elements, 100 mm

- lens: US2696758A/example-1
- source: US2696758A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 6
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

A camera lens from the patent "Wide-angle photographic objective". It has 6 elements with spherical
surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 8. The lens table prints only the whole space. The Zemax file has the
  stop 4.069 behind surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 341.16 | 20.96 | 1.6751 / 32.3 | element 1 |
| 2 | 2877.39 | 1.06 | air |  |
| 3 | 350.66 | 5.24 | 1.6204 / 60.2 | element 2 |
| 4 | 66.65 | 111.46 | air |  |
| 5 | 135.69 | 15.72 | 1.6204 / 60.2 | element 3 |
| 6 | -323.65 | 0.53 | air |  |
| 7 | 72.7 | 15.33 | 1.6204 / 60.2 | element 4 |
| 8 | 197.31 | 9.78 | air |  |
| 9 | -83.71 | 2.22 | 1.6287 / 35.3 | element 5 |
| 10 | 64.93 | 7.03 | air |  |
| 11 | 323.65 | 8.9 | 1.6204 / 60.2 | element 6 |
| 12 | -54.08 | 135.08 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 135.08 | mm | 0.54 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02696758-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 101.01. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: index of surface 1: 1.6751 here, 1.6727 there; index of
  surface 9: 1.6287 here, 1.60342 or 1.62588 or 1.62588 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 101.007), `bf`
  (calculated 134.368). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
