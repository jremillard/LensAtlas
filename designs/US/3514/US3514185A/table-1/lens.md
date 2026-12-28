# Microscope objective, 9 elements, 8.142 mm

- lens: US3514185A/table-1
- source: US3514185A
- example: Table 1, page 3 of the PDF
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.142
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective from the patent "MICROSCOPE OBJECTIVE OF HIGH RESOLVING POWER". It has 9
elements with spherical surfaces only. The focal length is 8.142 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.9514 | 1.15 | 1.44628 / 67.2 | element 1 |
| 2 | 11.0132 | 2.17 | 1.43386 / 94.9 | element 2 |
| 3 | -8.6654 | 0.69 | air |  |
| 4 | 464.2827 | 3.5 | 1.713 / 53.9 | element 3 |
| 5 | -13.5484 | 0.64 | air |  |
| 6 | 25.7478 | 2.76 | 1.79668 / 45.3 | element 4 |
| 7 | -10.4 | 1.29 | 1.80518 / 25.5 | element 5 |
| 8 | -21.8695 | 0.05 | air |  |
| 9 | 10.65 | 1.99 | 1.713 / 53.9 | element 6 |
| 10 | 86.5722 | 0.41 | air |  |
| 11 | -35.9346 | 2.42 | 1.80518 / 25.5 | element 7 |
| 12 | 8.9307 | 2.9 | air |  |
| 13 | -8.1872 | 1.3 | 1.7495 / 35 | element 8 |
| 14 | 12.2654 | 1.47 | air |  |
| 15 | 33.6828 | 2.89 | 1.79631 / 40.9 | element 9 |
| 16 | -11.4213 | -9.632 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.1417 | mm | 0.0326 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03514185-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
