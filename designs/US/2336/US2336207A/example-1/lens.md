# Camera lens, 8 elements, 100 mm, f/1.5

- lens: US2336207A/example-1
- source: US2336207A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.5
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Lens". It has 8 elements with spherical surfaces only. The focal
length is 100 mm at f/1.5, with a half field of 22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 9. The lens table prints only the whole space. The Zemax file has the
  stop 2.6 behind surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.2 | 12.3 | 1.755 / 47.2 | element 1 |
| 2 | 903 | 0.4 | air |  |
| 3 | 45.2 | 19.2 | 1.617 / 55 | element 2 |
| 4 | -185.8 | 4 | 1.649 / 33.8 | element 3 |
| 5 | 30.8 | 13.9 | air |  |
| 6 | -53.5 | 4 | 1.558 / 45.5 | element 4 |
| 7 | 40.9 | 9.9 | 1.511 / 63.5 | element 5 |
| 8 | -3980 | 6 | 1.755 / 47.2 | element 6 |
| 9 | -82.7 | 5.6 | air |  |
| 10 | 321 | 4 | 1.617 / 38.5 | element 7 |
| 11 | 55.8 | 12.3 | 1.755 / 47.2 | element 8 |
| 12 | -127.9 | 48.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 48.7 | mm | 0.195 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02336207-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 100.68. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: index of surface 10: 1.617 here, 1.62045 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.676), `bf`
  (calculated 49.1006). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
