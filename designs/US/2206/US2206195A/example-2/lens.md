# Eyepiece, 4 elements, 100 mm

- lens: US2206195A/example-2
- source: US2206195A
- example: Example 2, page 4 of the PDF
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
| 1 | 740 | 30 | 1.5163 / 64 | element 1 |
| 2 | -140 | 0.6 | air |  |
| 3 | 183 | 40 | 1.5163 / 64 | element 2 |
| 4 | -114 | 6.7 | 1.7174 / 29.5 | element 3 |
| 5 | -1450 | 0.6 | air |  |
| 6 | 101 | 23 | 1.5163 / 64 | element 4 |
| 7 | infinity | 61.6518 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- An AI read the table from the image of page 4 of the PDF, because the text of the patent office
  has reading errors there (see text.md). A program compared the numbers with the Zemax file
  `US02206195-2.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 67 behind surface 7 as printed in the patent. The lens
  is traced towards the eye with parallel light, so this place is not used.
- Field: the patent prints a diameter of 115 for the image field diaphragm in the front focal plane,
  for a focal length of 100. The lens is traced towards the eye with parallel light, so this value
  is not used.
