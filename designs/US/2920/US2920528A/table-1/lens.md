# Camera lens, 6 elements, 1 mm, f/2

- lens: US2920528A/table-1
- source: US2920528A
- example: Table 1, page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 6 elements with spherical surfaces
only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.1176 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1 | 0.11615 | 1.713 / 53.89 | element 1 |
| 2 | -3.09812 | 0.0605 | 1.59551 / 39.2 | element 2 |
| 3 | 3.28173 | 0.00302 | air |  |
| 4 | 0.3552 | 0.1127 | 1.6727 / 32.23 | element 3 |
| 5 | 0.26256 | 0.23763 | air |  |
| 6 | -0.30759 | 0.0484 | 1.7847 / 26.1 | element 4 |
| 7 | 4.25209 | 0.14779 | 1.744 / 44.9 | element 5 |
| 8 | -0.41018 | 0.00302 | air |  |
| 9 | 3.40194 | 0.11494 | 1.744 / 44.9 | element 6 |
| 10 | -0.88584 | 0.8022 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Table 1 |
| bf | paraxial focus from the last surface of the table |  | 0.8022 | mm | 0.006 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02920528-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 0.809526). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
