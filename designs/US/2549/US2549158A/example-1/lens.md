# Eyepiece, 6 elements, 100 mm

- lens: US2549158A/example-1
- source: US2549158A
- example: Example 1, page 4 of the PDF
- type: eyepiece
- elements: 6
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

An eyepiece from the patent "Wide-angle eyepiece lens system". It has 6 elements with spherical
surfaces only. The focal length is 100 mm, with an apparent half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -170.7 | 88.6 | 1.575 / 41.3 | element 1 |
| 2 | -98 | 14.3 | 1.6433 / 47.8 | element 2 |
| 3 | -180 | 0.6 | air |  |
| 4 | 449 | 34.3 | 1.6138 / 56.3 | element 3 |
| 5 | -373 | 0.6 | air |  |
| 6 | 174 | 31.4 | 1.6138 / 56.3 | element 4 |
| 7 | 2186 | 0.6 | air |  |
| 8 | 91.4 | 35.7 | 1.6138 / 56.3 | element 5 |
| 9 | infinity | 4.3 | 1.6989 / 30.1 | element 6 |
| 10 | 101.5 | 66.4603 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02549158-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the patent gives a half angle of 40 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
