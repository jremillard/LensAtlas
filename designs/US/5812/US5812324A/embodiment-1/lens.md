# Eyepiece, 6 elements, 15 mm

- lens: US5812324A/embodiment-1
- source: US5812324A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Nikon Corporation from the patent "Eyepiece with large eye relief". It has 6 elements
with spherical surfaces only. The focal length is 15 mm, with an apparent half field of 28 degrees.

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
| 1 | -35 | 1.4 | 1.517 / 64.1 | element 1 |
| 2 | 16.3 | 2.5 | 1.805 / 25.5 | element 2 |
| 3 | 25.6 | 12.6 | air |  |
| 4 | -88.1 | 7.5 | 1.62 / 60.1 | element 3 |
| 5 | -24.1 | 0.2 | air |  |
| 6 | 48.8 | 9.4 | 1.62 / 60.1 | element 4 |
| 7 | -17.1 | 1.5 | 1.805 / 25.5 | element 5 |
| 8 | -47.8 | 0.2 | air |  |
| 9 | 26.9 | 4.8 | 1.62 / 60.1 | element 6 |
| 10 | -174.3 | 18.4366 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15 | mm | 0.06 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05812324-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 19 behind surface 10 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Aperture: the plots of the patent are labelled up to F-number 3.3. It is the pupil at the
  observer's eye. The lens is traced towards the eye with parallel light, so this value is not used.
- Field: the patent gives a half angle of 28 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
