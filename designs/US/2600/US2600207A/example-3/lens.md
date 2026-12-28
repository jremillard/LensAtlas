# Camera lens, 8 elements, 1 mm, f/2.5

- lens: US2600207A/example-3
- source: US2600207A
- example: Example 3, page 3 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four component optical objectives having four internal contact
surfaces". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/2.5, with a
half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.0689 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7169 | 0.19 | 1.7183 / 48.1 | element 1 |
| 2 | -1.6207 | 0.05 | 1.5784 / 41.2 | element 2 |
| 3 | 1.4925 | 0.002 | air |  |
| 4 | 0.3021 | 0.1012 | 1.6155 / 55.6 | element 3 |
| 5 | 0.7169 | 0.03 | 1.7009 / 30.2 | element 4 |
| 6 | 0.227 | 0.1388 | air |  |
| 7 | -0.286 | 0.03 | 1.6993 / 41.4 | element 5 |
| 8 | -1.1751 | 0.074 | 1.6126 / 59.3 | element 6 |
| 9 | -0.3484 | 0.002 | air |  |
| 10 | 3.2154 | 0.04 | 1.5784 / 41.2 | element 7 |
| 11 | 0.5556 | 0.15 | 1.7183 / 48.1 | element 8 |
| 12 | -0.9311 | 0.5671 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02600207-3.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 2: 1.5784 here, 1.57501 there; index of
  surface 5: 1.7009 here, 1.69895 there; index of surface 7: 1.6993 here, 1.70154 there; index of
  surface 8: 1.6126 here, 1.62299 there; index of surface 10: 1.5784 here, 1.57501 there.
- The text prints the radius of surface 7 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
