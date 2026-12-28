# Camera lens, 5 elements, 1 mm, f/2.6

- lens: US2601367A/example-1
- source: US2601367A
- example: Example 1 (the only one), page 2 of the PDF
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Four-component optical objectives". It has 5 elements with spherical
surfaces only. The focal length is 1 mm at f/2.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 7. The lens table prints only the whole space. The Zemax file has the
  stop 0.08 behind surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.625 | 0.07 | 1.5882 / 61.4 | element 1 |
| 2 | 10 | 0.002 | air |  |
| 3 | 0.4545 | 0.17 | 1.5882 / 61.4 | element 2 |
| 4 | 0.6667 | 0.038 | air |  |
| 5 | -1.8182 | 0.06 | 1.7181 / 48.1 | element 3 |
| 6 | -0.3448 | 0.035 | 1.6502 / 33.8 | element 4 |
| 7 | 0.3077 | 0.16 | air |  |
| 8 | 0.7042 | 0.065 | 1.6544 / 46.2 | element 5 |
| 9 | -0.9643 | 0.5679 | air | to the image |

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
  `US02601367-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 6: 1.6502 here, 1.64831 there; index of
  surface 8: 1.6544 here, 1.65224 there.
