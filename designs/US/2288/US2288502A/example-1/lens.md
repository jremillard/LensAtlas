# Camera lens, 4 elements, 1 mm, f/3.5

- lens: US2288502A/example-1
- source: US2288502A
- example: Example 1, page 2 of the PDF
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Optical objective". It has 4 elements with spherical surfaces only.
The focal length is 1 mm at f/3.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: -0.01497 behind surface 6, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.3341 | 0.068 | 1.613 / 59.4 | element 1 |
| 2 | -2.748 | 0.0515 | air |  |
| 3 | -0.5887 | 0.0134 | 1.579 / 40.4 | element 2 |
| 4 | 0.7633 | 0.0196 | air |  |
| 5 | -16.62 | 0.0134 | 1.579 / 40.4 | element 3 |
| 6 | 0.3816 | 0.0618 | air |  |
| 7 | 1.198 | 0.0587 | 1.613 / 59.4 | element 4 |
| 8 | -0.4335 | 0.8334 | air | to the image |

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
  `US02288502-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 3: 1.579 here, 1.58144 there; index of
  surface 5: 1.579 here, 1.58144 there.
- The distance is negative because the stop of the Zemax file is a plane 0.01497 in front of the
  vertex of surface 6. A real diaphragm stands in the air space.
