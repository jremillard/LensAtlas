# Camera lens, 4 elements, 100 mm, f/6.3

- lens: US2518719A/example-1
- source: US2518719A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 6.3
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Wide-angle camera objective". It has 4 elements with spherical
surfaces only. The focal length is 100 mm at f/6.3, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 5 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.1 | 4.78 | 1.611 / 57.2 | element 1 |
| 2 | 47.5 | 0.63 | air |  |
| 3 | 19.4 | 2.15 | 1.649 / 33.8 | element 2 |
| 4 | 14 | 12.5 | air |  |
| 5 | -18.5 | 1.99 | 1.649 / 33.8 | element 3 |
| 6 | -33.7 | 0.8 | air |  |
| 7 | -69.3 | 6.36 | 1.611 / 58.8 | element 4 |
| 8 | -21.7 | 90.25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 90.25 | mm | 0.361 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02518719-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 99.326. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- The Zemax file differs from the patent: index of surface 7: 1.611 here, 1.61272 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 99.3257), `bf`
  (calculated 89.4526). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
