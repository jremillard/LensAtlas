# Eyepiece, 5 elements, 100 mm, f/3.75

- lens: US4099842A/example-2
- source: US4099842A
- example: Example 2 in text.md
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
- reading: program

## Description

An eyepiece by Nippon Kogaku K.K. from the patent "Wide field eyepiece lens system". It has 5
elements with spherical surfaces only. The focal length is 100 mm at f/3.75, with a half field of 35
degrees.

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
| 1 | -120.8 | 56 | 1.62041 / 60.3 | element 1 |
| 2 | -134.4 | 1.6 | air |  |
| 3 | 387.7 | 52 | 1.62041 / 60.3 | element 2 |
| 4 | -100 | 8 | 1.80518 / 25.5 | element 3 |
| 5 | -320.3 | 1.6 | air |  |
| 6 | 237.5 | 24 | 1.62041 / 60.3 | element 4 |
| 7 | -1679.6 | 1.6 | air |  |
| 8 | 132 | 24 | 1.62041 / 60.3 | element 5 |
| 9 | 589.2 | 84.359 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | the lens table of Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04099842-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 84.5 behind surface 9 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Field: the patent gives a half angle of 35 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
- Aperture: the patent gives F-number 3.75. It belongs to the pupil at the observer's eye. The lens
  is traced towards the eye with parallel light, so this value is not used.
