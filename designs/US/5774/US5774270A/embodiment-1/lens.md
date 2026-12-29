# Eyepiece, 6 elements, 17.5 mm

- lens: US5774270A/embodiment-1
- source: US5774270A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Corporation from the patent "Wide-field eyepiece lens". It has 6 elements with
spherical surfaces only. The focal length is 17.5 mm, with an apparent half field of 30 degrees.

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
| 1 | -50 | 1.5 | 1.80458 / 25.5 | element 1 |
| 2 | 21 | 9 | 1.62041 / 60.14 | element 2 |
| 3 | -33 | 0.2 | air |  |
| 4 | 300 | 6 | 1.713 / 53.93 | element 3 |
| 5 | -25 | 1.5 | 1.80458 / 25.5 | element 4 |
| 6 | -80 | 0.2 | air |  |
| 7 | 71.5 | 4 | 1.713 / 53.93 | element 5 |
| 8 | -71.5 | 0.2 | air |  |
| 9 | 23.5 | 4.7 | 1.62041 / 60.14 | element 6 |
| 10 | 357.585 | 16.4181 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.5 | mm | 0.07 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05774270-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 17.1 behind surface 10 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Aperture: the plots of the patent are labelled up to F-number 5.8. It is the pupil at the
  observer's eye. The lens is traced towards the eye with parallel light, so this value is not used.
- Field: the patent gives a half angle of 30 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
