# Eyepiece, 5 elements, 15.75 mm

- lens: US1759529A/example-1
- source: US1759529A
- example: Example 1, page 2 of the PDF
- type: eyepiece
- elements: 5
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

An eyepiece from the patent "Ocular". It has 5 elements with spherical surfaces only. The focal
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
| 1 | infinity | 4 | 1.6139 / 56.4 | element 1 |
| 2 | -15.73693 | 0.1 | air |  |
| 3 | 52 | 1.5 | 1.6733 / 32 | element 2 |
| 4 | 15 | 12 | 1.6139 / 56.4 | element 3 |
| 5 | -15 | 1.5 | 1.6733 / 32 | element 4 |
| 6 | -52 | 0.1 | air |  |
| 7 | 26 | 3 | 1.6139 / 56.4 | element 5 |
| 8 | 110.3418 | 6.6 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.75 | mm | 0.063 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 6.6 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 2 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US01759529-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The text prints the radius of surface 2, 3, 4, 5, 6, 7, 8 with the other sign. With the sign used
  here, which is that of the Zemax file, the printed focal length follows.
- **Doubtful values:** the table gives other values than these: `bf` (calculated 6.66462). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
