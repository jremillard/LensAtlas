# Eyepiece, 5 elements, 25 mm

- lens: US5877900A/table-1
- source: US5877900A
- example: Table 1 in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 25
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Corporation from the patent "Eyepiece with wide field of view". It has 5
elements with spherical surfaces only. The focal length is 25 mm, with an apparent half field of
27.5 degrees.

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
| 1 | 211.85 | 4.5 | 1.79631 / 40.9 | element 1 |
| 2 | -38.49 | 6.2 | air |  |
| 3 | -22.09 | 2 | 1.80518 / 25.4 | element 2 |
| 4 | 45.69 | 6.5 | 1.5168 / 64.1 | element 3 |
| 5 | -33.56 | 0.2 | air |  |
| 6 | 85.17 | 4.5 | 1.713 / 53.9 | element 4 |
| 7 | -51.09 | 0.2 | air |  |
| 8 | 32.31 | 4.5 | 1.7481 / 52.3 | element 5 |
| 9 | 303.97 | 18.9963 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05877900-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 19 behind surface 9 as printed in the patent. The lens
  is traced towards the eye with parallel light, so this place is not used.
- Aperture: the plots of the patent are labelled with F-number 1.1 at a height of 12.5. It is the
  pupil at the observer's eye. The lens is traced towards the eye with parallel light, so this value
  is not used.
- Field: the patent gives a half angle of 27.5 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
