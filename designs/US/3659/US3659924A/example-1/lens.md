# Microscope objective, 8 elements, 1.828 mm

- lens: US3659924A/example-1
- source: US3659924A
- example: Example 1, page 3 of the PDF
- type: microscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.828
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by American Optical Corporation from the patent "FOUR MEMBER 100X MICROSCOPE
OBJECTIVE". It has 8 elements with spherical surfaces only. The focal length is 1.828 mm.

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
| 1 | infinity | 0.5 | 1.517 / 64.54 | element 1 |
| 2 | -1.239 | 1.5 | 1.8805 / 41.01 | element 2 |
| 3 | -1.571 | 0.02 | air |  |
| 4 | -11.94 | 2.788 | 1.8805 / 41.01 | element 3 |
| 5 | -4.874 | 0.3 | air |  |
| 6 | 13.456 | 3.32 | 1.78833 / 50.47 | element 4 |
| 7 | -4.2 | 1.2 | 1.80491 / 25.42 | element 5 |
| 8 | 4.996 | 3.28 | 1.48651 / 84.46 | element 6 |
| 9 | -21.853 | 12.74 | air |  |
| 10 | 7.3 | 3.08 | 1.80784 / 40.74 | element 7 |
| 11 | infinity | 1.2 | 1.6171 / 53.9 | element 8 |
| 12 | 4.566 | -12.6726 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8277 | mm | 0.00731 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US03659924-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
