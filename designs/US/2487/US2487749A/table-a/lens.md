# Camera lens, 5 elements, 1 mm, f/1.9

- lens: US2487749A/table-a
- source: US2487749A
- example: Table A, page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four component optical objective". It has 5 elements with spherical
surfaces only. The focal length is 1 mm at f/1.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.1073 behind surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5798 | 0.0876 | 1.61 / 53.3 | element 1 |
| 2 | 5.584 | 0 | air |  |
| 3 | 0.311 | 0.1462 | 1.61 / 53.3 | element 2 |
| 4 | infinity | 0.0277 | 1.7 / 30.3 | element 3 |
| 5 | 0.2059 | 0.2075 | air |  |
| 6 | -0.2664 | 0.1337 | 1.613 / 59.3 | element 4 |
| 7 | -0.3069 | 0 | air |  |
| 8 | 0.981 | 0.0646 | 1.613 / 59.3 | element 5 |
| 9 | -3.327 | 0.5276 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Table A |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02487749-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 4: 1.7 here, 1.7 there.
