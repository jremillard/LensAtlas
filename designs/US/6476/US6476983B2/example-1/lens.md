# Eyepiece, 7 elements, 11.965 mm

- lens: US6476983B2/example-1
- source: US6476983B2
- example: Example 1 in text.md
- type: eyepiece
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.965
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Canon Kabushiki Kaisha from the patent "Eyepiece lens, objective lens, and optical
apparatus having them". It has 7 elements with spherical surfaces only. The focal length is 11.965
mm, with an apparent half field of 33 degrees.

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
| 1 | -11.315 | 1 | 1.48749 / 70.2 | element 1 |
| 2 | 33.749 | 2.15 | air |  |
| 3 | -27.454 | 4.35 | 1.834 / 37.2 | element 2 |
| 4 | -11.85 | 9.5 | air |  |
| 5 | -17.426 | 1.3 | 1.84666 / 23.8 | element 3 |
| 6 | 197.696 | 8 | 1.6968 / 55.5 | element 4 |
| 7 | -17.58 | 0.2 | air |  |
| 8 | infinity | 4.35 | 1.6968 / 55.5 | element 5 |
| 9 | -35.76 | 0.2 | air |  |
| 10 | 25.434 | 1.4 | 1.80518 / 25.4 | element 6 |
| 11 | 16.518 | 7.55 | 1.6968 / 55.5 | element 7 |
| 12 | -171.524 | 14.8241 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.96471 | mm | 0.0479 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06476983-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 15 behind surface 12 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Aperture: the plots of the patent are labelled with a pupil diameter of 3.3. It is the pupil at
  the observer's eye. The lens is traced towards the eye with parallel light, so this value is not
  used.
- Field: the patent gives a half angle of 33 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
