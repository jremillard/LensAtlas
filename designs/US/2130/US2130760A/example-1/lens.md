# Camera lens, 8 elements, 0.99 mm, f/2

- lens: US2130760A/example-1
- source: US2130760A
- example: Example 1, page 5 of the PDF
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.99
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Lens". It has 8 elements with spherical surfaces only. The focal
length is 0.99 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 6. The lens table prints only the whole space. The Zemax file has the
  stop 0.08 behind surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6921 | 0.082 | 1.613 / 59.3 | element 1 |
| 2 | 2.632 | 0.001 | air |  |
| 3 | 0.385 | 0.062 | 1.621 / 60.4 | element 2 |
| 4 | 0.6985 | 0.04 | 1.576 / 41.4 | element 3 |
| 5 | 0.201 | 0.054 | 1.621 / 60.4 | element 4 |
| 6 | 0.25 | 0.16 | air |  |
| 7 | -0.289 | 0.054 | 1.621 / 60.4 | element 5 |
| 8 | -0.2132 | 0.04 | 1.576 / 41.4 | element 6 |
| 9 | -5 | 0.045 | 1.623 / 56.4 | element 7 |
| 10 | -0.4071 | 0.001 | air |  |
| 11 | 2.632 | 0.06 | 1.623 / 56.4 | element 8 |
| 12 | -0.8862 | 0.704 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9897 | mm | 0.006 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 5 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02130760-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 1: 1.613 here, 1.62299 there.
