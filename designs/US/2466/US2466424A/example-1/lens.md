# Camera lens, 7 elements, 100 mm, f/4.5

- lens: US2466424A/example-1
- source: US2466424A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four component highly corrected wide angular field objective with
small petzval sum". It has 7 elements with spherical surfaces only. The focal length is 100 mm at
f/4.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 7.8 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.6 | 6.2 | 1.62 / 60.3 | element 1 |
| 2 | 103.6 | 2.7 | air |  |
| 3 | 31.9 | 6 | 1.697 / 56.1 | element 2 |
| 4 | 150 | 4.2 | 1.575 / 41.4 | element 3 |
| 5 | 22.2 | 11.8 | air |  |
| 6 | -30 | 4.1 | 1.575 / 41.4 | element 4 |
| 7 | 184.2 | 6.3 | 1.638 / 55.5 | element 5 |
| 8 | -42.6 | 0.65 | air |  |
| 9 | infinity | 5.5 | 1.744 / 45.8 | element 6 |
| 10 | -33.9 | 2.1 | 1.605 / 38 | element 7 |
| 11 | -123.8 | 75.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 75.8 | mm | 0.303 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02466424-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: radius of surface 7: 184.2 here, 190.513 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 76.2328). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
