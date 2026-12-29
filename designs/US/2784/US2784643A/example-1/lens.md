# Camera lens, 6 elements, 1 mm, f/1.8

- lens: US2784643A/example-1
- source: US2784643A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four-membered gauss type double photographic objective". It has 6
elements with spherical surfaces only. The focal length is 1 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.1473 behind surface 5, from the Zemax file. The patent prints only the whole space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7505 | 0.09002 | 1.71785 / 47.9 | element 1 |
| 2 | 2.70684 | 0.001 | air |  |
| 3 | 0.39269 | 0.16507 | 1.6662 / 48.7 | element 2 |
| 4 | infinity | 0.01996 | 1.67197 / 32.3 | element 3 |
| 5 | 0.25649 | 0.23992 | air |  |
| 6 | -0.3187 | 0.07026 | 1.67197 / 32.3 | element 4 |
| 7 | infinity | 0.08982 | 1.71785 / 47.9 | element 5 |
| 8 | -0.43515 | 0.001 | air |  |
| 9 | 2.21163 | 0.07984 | 1.6662 / 48.7 | element 6 |
| 10 | -0.88794 | 0.6121 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02784643-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 5: 0.23992 here, 0.139898 there.
- The space around the stop is a little different in the Zemax file. The stop is put at the same
  fraction of the printed space.
