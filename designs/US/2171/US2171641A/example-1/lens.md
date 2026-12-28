# Camera lens, 7 elements, 1 mm

- lens: US2171641A/example-1
- source: US2171641A
- example: Example 1 (the only one), page 3 of the PDF
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens from the patent "Photographic objective". It has 7 elements with spherical surfaces
only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 5. The lens table prints only the whole space. The Zemax file has the
  stop 0.113 behind surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.578 | 0.108 | 1.564 / 61 | element 1 |
| 2 | 5.24 | 0.003 | air |  |
| 3 | 0.31 | 0.108 | 1.62 / 60 | element 2 |
| 4 | 0.693 | 0.042 | 1.673 / 32 | element 3 |
| 5 | 0.218 | 0.193 | air |  |
| 6 | -0.33 | 0.069 | 1.592 / 58 | element 4 |
| 7 | -0.227 | 0.031 | 1.533 / 49 | element 5 |
| 8 | 5.71 | 0.008 | air |  |
| 9 | -12.3 | 0.058 | 1.62 / 60 | element 6 |
| 10 | -0.539 | 0.003 | air |  |
| 11 | 1.101 | 0.081 | 1.62 / 60 | element 7 |
| 12 | -1.348 | 0.525 | air | to the image |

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
  `US02171641-1.zmx` from the page [primes](https://www.lens-designs.com/photographic-primes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
