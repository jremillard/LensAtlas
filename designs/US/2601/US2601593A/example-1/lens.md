# Camera lens, 6 elements, 1 mm, f/4

- lens: US2601593A/example-1
- source: US2601593A
- example: Example 1, page 5 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four component optical objective". It has 6 elements with spherical
surfaces only. The focal length is 1 mm at f/4, with a half field of 36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.026 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2273 | 0.06 | 1.7 / 41.2 | element 1 |
| 2 | 0.3846 | 0.04 | 1.7 / 30.3 | element 2 |
| 3 | 0.1695 | 0.025 | air |  |
| 4 | 0.2801 | 0.03 | 1.61 / 57.3 | element 3 |
| 5 | 0.505 | 0.052 | air |  |
| 6 | -0.7692 | 0.045 | 1.61 / 57.3 | element 4 |
| 7 | -0.3663 | 0.027 | air |  |
| 8 | -0.1961 | 0.035 | 1.7 / 30.3 | element 5 |
| 9 | -0.4762 | 0.055 | 1.7 / 41.2 | element 6 |
| 10 | -0.2346 | 0.8146 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 5 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02601593-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 9: 1.7 here, 1.7 there; index of surface
  8: 1.7 here, 1.7 there; index of surface 2: 1.7 here, 1.7 there; index of surface 1: 1.7 here, 1.7
  there.
