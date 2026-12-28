# Camera lens, 6 elements, 100 mm, f/1.3

- lens: US2297452A/example-1
- source: US2297452A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 6 elements with spherical surfaces
only. The focal length is 100 mm at f/1.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 6.82 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.9 | 17.76 | 1.5338 / 55.4 | element 1 |
| 2 | -167.68 | 3.94 | 1.7283 / 28.3 | element 2 |
| 3 | -1183.62 | 2.96 | air |  |
| 4 | 50.8 | 18.74 | 1.623 / 58.1 | element 3 |
| 5 | -986.34 | 3.94 | 1.7283 / 28.3 | element 4 |
| 6 | 98.64 | 12.82 | air |  |
| 7 | infinity | 5.92 | 1.6073 / 49.2 | element 5 |
| 8 | 28.6 | 12.82 | air |  |
| 9 | 47.34 | 13.32 | 1.6074 / 56.7 | element 6 |
| 10 | -108.5 | 34.875 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 34.875 | mm | 0.14 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02297452-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
