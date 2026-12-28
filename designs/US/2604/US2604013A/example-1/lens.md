# Camera lens, 7 elements, 100 mm, f/0.75

- lens: US2604013A/example-1
- source: US2604013A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 0.75
- half_field_deg: 7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Ultrahigh-aperture five component objectives". It has 7 elements with
spherical surfaces only. The focal length is 100 mm at f/0.75, with a half field of 7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.45 | 15.12 | 1.611 / 58.8 | element 1 |
| 2 | 533.5 | 8.78 | air |  |
| 3 | 106.34 | 16.48 | 1.611 / 58.8 | element 2 |
| 4 | 263.3 | 30.32 | air |  |
| 5 | -177.84 | 7.56 | 1.72 / 29.3 | element 3 |
| 6 | 62.83 | 20.16 | 1.734 / 51.2 | element 4, stop |
| 7 | 193.16 | 3.65 | air |  |
| 8 | 103.06 | 15.75 | 1.611 / 58.8 | element 5 |
| 9 | -873.8 | 32.07 | air |  |
| 10 | 42.61 | 15.22 | 1.697 / 56.2 | element 6 |
| 11 | 177 | 21.07 | air |  |
| 12 | -46.97 | 3.54 | 1.523 / 58.6 | element 7 |
| 13 | infinity | 6.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 6.6 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02604013-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.611 here, 1.61272 there; index of
  surface 3: 1.611 here, 1.61272 there; thickness of surface 4: 30.32 here, 46.7593 there; index of
  surface 8: 1.611 here, 1.61272 there; thickness of surface 9: 32.07 here, 13.3032 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.43447). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The patent prints an image distance of 6.6 only for a close object at magnification 1/16, without
  its distance.
