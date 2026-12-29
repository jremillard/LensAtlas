# Eyepiece, 6 elements, 100 mm

- lens: US2549158A/example-3
- source: US2549158A
- example: Example 3, page 4 of the PDF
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
| 1 | -241 | 45.1 | 1.62 / 36.3 | element 1 |
| 2 | -80.3 | 3.4 | 1.6889 / 31.1 | element 2 |
| 3 | 307.2 | 52.1 | 1.6073 / 59.5 | element 3 |
| 4 | -176.7 | 0.9 | air |  |
| 5 | 550.5 | 31.6 | 1.6073 / 59.5 | element 4 |
| 6 | -329.5 | 0.8 | air |  |
| 7 | 190.8 | 30.2 | 1.6073 / 59.5 | element 5 |
| 8 | infinity | 0.6 | air |  |
| 9 | 98.7 | 42.3 | 1.6073 / 59.5 | element 6 |
| 10 | 104.6 | 65.5695 | air | to the image |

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
  `US02549158-3.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Field: the patent gives a half angle of 40 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
