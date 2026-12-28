# Camera lens, 6 elements, 100 mm, f/3.8

- lens: US2382669A/example-1
- source: US2382669A
- example: Example 1, page 4 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Telephoto lens". It has 6 elements with spherical surfaces only. The
focal length is 100 mm at f/3.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 5.1 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.4 | 4.7 | 1.516 / 64 | element 1 |
| 2 | -200 | 2 | 1.617 / 36.6 | element 2 |
| 3 | 82.2 | 7.7 | air |  |
| 4 | 23.5 | 3.7 | 1.516 / 64 | element 3 |
| 5 | 266.7 | 1.6 | 1.617 / 36.6 | element 4 |
| 6 | 43.8 | 28.1 | air |  |
| 7 | -13.6 | 2 | 1.611 / 57.2 | element 5 |
| 8 | -72.6 | 4 | 1.605 / 38.2 | element 6 |
| 9 | -22.3 | 32.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 32.7 | mm | 0.131 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02382669-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 8: 1.605 here, 1.60342 or 1.60342 or
  1.62435 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 33.3354). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
