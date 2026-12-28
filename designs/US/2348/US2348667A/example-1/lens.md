# Camera lens, 7 elements, 1 mm, f/2

- lens: US2348667A/example-1
- source: US2348667A
- example: Example 1, page 3 of the PDF
- type: camera lens
- elements: 7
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

A camera lens from the patent "Optical objective". It has 7 elements with spherical surfaces only.
The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.02506 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.797 | 0.0698 | 1.644 / 48.3 | element 1 |
| 2 | infinity | 0.0031 | air |  |
| 3 | 0.3874 | 0.1037 | 1.644 / 48.3 | element 2 |
| 4 | -2.281 | 0.0308 | 1.579 / 41.2 | element 3 |
| 5 | 0.4107 | 0.077 | air |  |
| 6 | -1.081 | 0.0308 | 1.749 / 27.8 | element 4 |
| 7 | 0.3916 | 0.0451 | air |  |
| 8 | -2.053 | 0.0308 | 1.529 / 51.6 | element 5 |
| 9 | 0.4667 | 0.1037 | 1.644 / 48.3 | element 6 |
| 10 | -1.466 | 0.0031 | air |  |
| 11 | 1.222 | 0.0821 | 1.644 / 48.3 | element 7 |
| 12 | -0.6464 | 0.6732 | air | to the image |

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
  `US02348667-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
