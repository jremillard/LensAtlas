# Eyepiece, 7 elements, 15.75 mm

- lens: US1759529A/example-2
- source: US1759529A
- example: Example 2, page 3 of the PDF
- type: eyepiece
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.75
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece from the patent "Ocular". It has 7 elements with spherical surfaces only. The focal
length is 15.75 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.6489 / 33.8 | element 1 |
| 2 | 21 | 6.2 | 1.5162 / 64 | element 2 |
| 3 | -18.2 | 0.1 | air |  |
| 4 | 50 | 0.5 | 1.6489 / 33.8 | element 3 |
| 5 | 25 | 6.5 | 1.5162 / 64 | element 4 |
| 6 | -25 | 0.5 | 1.6489 / 33.8 | element 5 |
| 7 | -33 | 0.1 | air |  |
| 8 | 27 | 8.7 | 1.5162 / 64 | element 6 |
| 9 | -21 | 0.5 | 1.6489 / 33.8 | element 7 |
| 10 | -45.2 | 8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.75 | mm | 0.063 | printed | the lens table of Example 2 |
| bf | paraxial focus from the last surface of the table |  | 8 | mm | 0.051 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US01759529-2.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f` (calculated 15.6813). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
