# Eyepiece, 4 elements, 100 mm

- lens: US1479229A/example-3
- source: US1479229A
- example: Example 3, page 3 of the PDF
- type: eyepiece
- elements: 4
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

An eyepiece from the patent "Eyelens system". It has 4 elements with spherical surfaces only. The
focal length is 100 mm.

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
| 1 | 204.68 | 18.6 | 1.5163 / 64 | element 1 |
| 2 | -74.21 | 4.1 | 1.6489 / 33.8 | element 2 |
| 3 | -151.75 | 0.2 | air |  |
| 4 | 84.4 | 18.6 | 1.5163 / 64 | element 3 |
| 5 | -148.42 | 4.1 | 1.6489 / 33.8 | element 4 |
| 6 | 6774.8 | 80.6915 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US01479229-3.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
