# Camera lens, 5 elements, 100 mm, f/3

- lens: US2416443A/example-1
- source: US2416443A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 3
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical system". It has 5 elements with spherical surfaces only. The
focal length is 100 mm at f/3, with a half field of 23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.36 | 7.45 | 1.506 / 57 | element 1 |
| 2 | 815 | 0 | air |  |
| 3 | 33.16 | 13.57 | 1.506 / 57 | element 2 |
| 4 | -125.5 | 1.69 | 1.591 / 31 | element 3 |
| 5 | 39.76 | 3.75 | air |  |
| 6 | -183.4 | 1.69 | 1.591 / 31 | element 4 |
| 7 | 28.41 | 6.5 | air | stop |
| 8 | 74.52 | 6.4 | 1.591 / 31 | element 5 |
| 9 | -67.57 | 59.61 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 59.61 | mm | 0.238 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02416443-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.506 here, 1.50137 there; index of
  surface 3: 1.506 here, 1.50137 there.
- **Doubtful values:** the table gives other values than these: `f` (calculated 99.5936). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- The text puts the diaphragm in the space behind surface 7, the Zemax file behind surface 5. The
  patent decides.
