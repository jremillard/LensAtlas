# Camera lens, 3 elements, 3 mm, f/2.8

- lens: US2720816A/example-1
- source: US2720816A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Cooke triplet type optical objective". It has 3 elements with
spherical surfaces only. The focal length is 3 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 4. The lens table prints only the whole space. The Zemax file has the
  stop 0.23 behind surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.266 | 0.662 | 1.6934 / 53.5 | element 1 |
| 2 | -8.506 | 0.09 | air |  |
| 3 | -2.548 | 0.275 | 1.6725 / 32.2 | element 2 |
| 4 | 0.997 | 0.44 | air |  |
| 5 | 2.548 | 0.18 | 1.6934 / 53.5 | element 3 |
| 6 | -2.548 | 1.9641 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02720816-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
