# Camera lens, 7 elements, 100 mm, f/2.5

- lens: US2466424A/example-2
- source: US2466424A
- example: Example 2, page 3 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four component highly corrected wide angular field objective with
small petzval sum". It has 7 elements with spherical surfaces only. The focal length is 100 mm at
f/2.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 6.7 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.7 | 5.8 | 1.62 / 60.4 | element 1 |
| 2 | 118.4 | 2.7 | air |  |
| 3 | 36 | 6.1 | 1.697 / 56.1 | element 2 |
| 4 | 189 | 5 | 1.575 / 41.4 | element 3 |
| 5 | 24.2 | 11.7 | air |  |
| 6 | -30.2 | 4.2 | 1.575 / 41.4 | element 4 |
| 7 | 297.8 | 6.2 | 1.62 / 60.4 | element 5 |
| 8 | -40.7 | 0.6 | air |  |
| 9 | infinity | 5.5 | 1.744 / 45.8 | element 6 |
| 10 | -36.6 | 2.1 | 1.617 / 38.5 | element 7 |
| 11 | -118.4 | 74.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 74.6 | mm | 0.298 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02466424-2.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 10: 1.617 here, 1.62045 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 74.9321). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
