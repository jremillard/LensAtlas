# Camera lens, 3 elements, 1 mm, f/5.9

- lens: US3536379A/example-1
- source: US3536379A
- example: Example 1 (the only one), page 4 of the PDF
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.9
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens from the patent "THREE LENS OBJECTIVE WITH GOOD CORRECTION OF THE SECONDARY SPECTRUM".
It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/5.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.51416 | 0.012 | 1.67245 / 45.8 | element 1 |
| 2 | 0.320041 | 0.025 | 1.54408 / 73 | element 2 |
| 3 | -0.320041 | 0.012 | 1.57125 / 55.8 | element 3 |
| 4 | -3.37378 | 0.9775 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US003536379_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
