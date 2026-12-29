# Eyepiece, 5 elements, 100 mm

- lens: US2637245A/example-3
- source: US2637245A
- example: Example 3, page 4 of the PDF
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

An eyepiece from the patent "Eyepiece for optical instruments". It has 5 elements with spherical
surfaces only. The focal length is 100 mm, with an apparent half field of 21 degrees.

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
| 1 | -133.1 | 9.88 | 1.7283 / 28.3 | element 1 |
| 2 | 120.8 | 19.76 | air |  |
| 3 | -198 | 25.93 | 1.5163 / 64 | element 2 |
| 4 | -61.7 | 0.25 | air |  |
| 5 | 142.3 | 24.7 | 1.5163 / 64 | element 3 |
| 6 | -271.7 | 0.25 | air |  |
| 7 | -819.4 | 12.35 | 1.7283 / 28.3 | element 4 |
| 8 | 185.7 | 28.4 | 1.6204 / 60.3 | element 5 |
| 9 | -138.3 | 136.2414 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02637245-3.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the patent gives a half angle of 21 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
