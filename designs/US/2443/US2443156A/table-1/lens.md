# Camera lens, 5 elements, 100 mm, f/5.4

- lens: US2443156A/table-1
- source: US2443156A
- example: Table 1, page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Astronomical photographic objectives". It has 5 elements with
spherical surfaces only. The focal length is 100 mm at f/5.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 2. The lens table prints only the whole space. The Zemax file has the
  stop 5.6 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.77 | 3.94 | 1.697 / 56.1 | element 1 |
| 2 | -206.8 | 10.6 | air |  |
| 3 | -38.56 | 3.16 | 1.649 / 33.8 | element 2 |
| 4 | -14.46 | 1.52 | 1.617 / 36.6 | element 3 |
| 5 | 16.59 | 2.63 | 1.62 / 60.3 | element 4 |
| 6 | 29.42 | 16.6 | air |  |
| 7 | 208.7 | 3.95 | 1.611 / 58.8 | element 5 |
| 8 | -40.54 | 73.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Table 1 |
| bf | paraxial focus from the last surface of the table |  | 73.7 | mm | 0.295 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02443156-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 7: 1.611 here, 1.61272 there.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 73.387). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
