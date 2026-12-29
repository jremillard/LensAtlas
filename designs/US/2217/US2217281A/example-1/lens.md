# Eyepiece, 4 elements, 100 mm

- lens: US2217281A/example-1
- source: US2217281A
- example: Example 1, page 3 of the PDF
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

An eyepiece from the patent "Telescope eyepiece". It has 4 elements with spherical surfaces only.
The focal length is 100 mm.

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
| 1 | 315 | 45 | 1.5687 / 63.1 | element 1 |
| 2 | -193 | 8.2 | 1.7283 / 28.3 | element 2 |
| 3 | 87.6 | 57 | 1.5687 / 63.1 | element 3 |
| 4 | -128 | 0.8 | air |  |
| 5 | 105.9 | 28.5 | 1.7015 / 41.1 | element 4 |
| 6 | infinity | 79.7912 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 3 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02217281-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 82 behind surface 6 as printed in the patent. The lens
  is traced towards the eye with parallel light, so this place is not used.
- Field: the patent prints a diameter of 120 for the image field diaphragm in the front focal plane,
  for a focal length of 100. The lens is traced towards the eye with parallel light, so this value
  is not used.
