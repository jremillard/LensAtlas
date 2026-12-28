# Camera lens, 4 elements, 1 mm, f/3.5

- lens: US2084714A/example-1
- source: US2084714A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Unsymmetrical photographic objective". It has 4 elements with
spherical surfaces only. The focal length is 1 mm at f/3.5, with a half field of 25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3242 | 0.0599 | 1.6202 / 60 | element 1 |
| 2 | -5.798 | 0.0655 | air |  |
| 3 | -0.585 | 0.0288 | 1.5785 / 42.3 | element 2 |
| 4 | 0.2761 | 0.0655 | air | stop |
| 5 | -5.798 | 0.0215 | 1.5315 / 49.1 | element 3 |
| 6 | 0.2618 | 0.0879 | 1.6202 / 60 | element 4 |
| 7 | -0.4236 | 0.8197 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02084714-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.6202 here, 1.717 there; index of
  surface 3: 1.5785 here, 1.72825 there; index of surface 5: 1.5315 here, 1.66446 there; index of
  surface 6: 1.6202 here, 1.717 there.
- The diaphragm is in the space behind surface 4. The patent does not print where.
