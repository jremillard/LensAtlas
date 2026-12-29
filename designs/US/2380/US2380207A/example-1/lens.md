# Camera lens, 5 elements, 100 mm, f/5.6

- lens: US2380207A/example-1
- source: US2380207A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Telephoto objective". It has 5 elements with spherical surfaces only.
The focal length is 100 mm at f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 9 behind surface 3, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16 | 4.8 | 1.498 / 67 | element 1 |
| 2 | -51.3 | 1.3 | 1.656 / 40.5 | element 2 |
| 3 | 49.3 | 21.1 | air |  |
| 4 | -11 | 1 | 1.5 / 61.6 | element 3 |
| 5 | -73.4 | 1.5 | 1.755 / 47.2 | element 4 |
| 6 | -30.8 | 0.05 | air |  |
| 7 | 508 | 1.2 | 1.755 / 47.2 | element 5 |
| 8 | -79.8 | 53.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 53.2 | mm | 0.213 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02380207-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 4: 1.5 here, 1.5 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 53.6552). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
