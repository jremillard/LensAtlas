# Eyepiece, 5 elements, 100 mm

- lens: US1478704A/example-2
- source: US1478704A
- example: Example 2, page 2 of the PDF
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece from the patent "Ocular". It has 5 elements with spherical surfaces only. The focal
length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -223.1 | 6.7 | 1.6202 / 36.2 | element 1 |
| 2 | 131.2 | 60 | 1.5163 / 64 | element 2 |
| 3 | -131.2 | 0.7 | air |  |
| 4 | 283.1 | 30.6 | 1.5163 / 64 | element 3 |
| 5 | -283.1 | 0.7 | air |  |
| 6 | 116.6 | 46.6 | 1.5163 / 64 | element 4 |
| 7 | -139.2 | 6.7 | 1.6202 / 36.2 | element 5 |
| 8 | -687.3 | 74.9508 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US01478704-2.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 8 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal length follows.
- **Doubtful values:** the table gives other values than these: `f` (calculated 100.499). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
- Stop: the pupil is at the observer's eye, 68.6 behind surface 8 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
