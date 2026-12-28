# Microscope objective, 9 elements, 5.46 mm

- lens: US3806231A/example-1
- source: US3806231A
- example: Example 1 in text.md
- type: microscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.46
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by Olympus Optical Company Limited from the patent "OBJECTIVE LENS SYSTEMS
HAVING A LARGE WORKING DISTANCE AND ADAPTED FOR USE IN MICROSCOPES". It has 9 elements with
spherical surfaces only. The focal length is 5.46 mm.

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
| 1 | -7.65 | 1.8 | 1.56384 / 60.7 | element 1 |
| 2 | -4.74 | 0.2 | air |  |
| 3 | 25.05 | 1.2 | 1.48656 / 84.5 | element 2 |
| 4 | -16.42 | 0.2 | air |  |
| 5 | 39.51 | 1.3 | 1.43389 / 95.2 | element 3 |
| 6 | -9.83 | 0.13 | air |  |
| 7 | 10.93 | 2.11 | 1.43389 / 95.2 | element 4 |
| 8 | -9.49 | 0.64 | 1.6134 / 43.8 | element 5 |
| 9 | -35.78 | 0.2 | air |  |
| 10 | 6.16 | 3.5 | 1.48656 / 84.5 | element 6 |
| 11 | -9.46 | 3.4 | 1.6727 / 32.1 | element 7 |
| 12 | 2.656 | 1.53 | air |  |
| 13 | -2.463 | 2.7 | 1.618 / 63.4 | element 8 |
| 14 | -4.52 | 0.16 | air |  |
| 15 | 12.91 | 1.24 | 1.48656 / 84.5 | element 9 |
| 16 | -15.61 | -13.0935 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.46 | mm | 0.0218 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US03806231-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 5.5144. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 5.51436). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
