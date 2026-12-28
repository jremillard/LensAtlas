# Eyepiece, 7 elements, 24.993 mm

- lens: US5579167A/table-2
- source: US5579167A
- example: Table 2 in text.md
- type: eyepiece
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.993
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Corporation from the patent "Super-wide field eyepiece". It has 7 elements with
spherical surfaces only. The focal length is 24.993 mm.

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
| 1 | 56.355 | 5 | 1.90265 | element 1 |
| 2 | -45.052 | 1.5 | 1.57501 | element 2 |
| 3 | 21.196 | 27.9 | air |  |
| 4 | 100.121 | 5 | 1.80411 | element 3 |
| 5 | -63.212 | 0.2 | air |  |
| 6 | 80.454 | 5.2 | 1.80411 | element 4 |
| 7 | -47.552 | 1.87 | 1.73038 | element 5 |
| 8 | 28.25 | 1.9 | air |  |
| 9 | 52.756 | 3.6 | 1.7481 | element 6 |
| 10 | -146.186 | 0.2 | air |  |
| 11 | 22.769 | 3.68 | 1.7481 / 12 | element 7 |
| 12 | 52.887 | 17.7205 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.993 | mm | 0.1 | printed | the lens table of Table 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05579167-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
