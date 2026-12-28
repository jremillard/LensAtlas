# Camera lens, 5 elements, 100 mm, f/6.3

- lens: US2441093A/example-2
- source: US2441093A
- example: Example 2, page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Telephoto lens". It has 5 elements with spherical surfaces only. The
focal length is 100 mm at f/6.3, with a half field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 6.75 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.8 | 3.39 | 1.572 / 57.4 | element 1 |
| 2 | -34.8 | 0.98 | 1.617 / 38.5 | element 2 |
| 3 | 61.3 | 8.76 | air |  |
| 4 | 17.7 | 1.67 | 1.62 / 60.3 | element 3 |
| 5 | 23.6 | 26.75 | air |  |
| 6 | -11.2 | 0.98 | 1.755 / 47.2 | element 4 |
| 7 | -64.9 | 0.05 | air |  |
| 8 | 190.9 | 2.46 | 1.575 / 41.4 | element 5 |
| 9 | -17.6 | 38.28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 38.28 | mm | 0.153 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02441093-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 100.65. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: index of surface 2: 1.617 here, 1.62045 there; radius of
  surface 8: 190.9 here, 180.799 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.647), `bf`
  (calculated 38.6982). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
