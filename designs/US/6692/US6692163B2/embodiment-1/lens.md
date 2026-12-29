# Eyepiece, 4 elements, 49.98 mm

- lens: US6692163B2/embodiment-1
- source: US6692163B2
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 49.98
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co, Ltd. from the patent "Single-lens reflex camera provided with
eyepiece". It has 4 elements with spherical surfaces only. The focal length is 49.98 mm.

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
| 1 | infinity | 80 | 1.51633 / 64.15 |  |
| 2 | infinity | 8.403 | air |  |
| 3 | 85.633 | 2 | 1.80518 / 25.42 | element 1 |
| 4 | 23.923 | 6.6 | 1.7725 / 49.6 | element 2 |
| 5 | -82.005 | 3.64 | air |  |
| 6 | 15.922 | 6.1 | 1.713 / 53.87 | element 3 |
| 7 | 48.005 | 1.96 | air |  |
| 8 | 131.75 | 1 | 1.58913 / 61.14 | element 4 |
| 9 | 11.325 | 28.4919 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 49.98 | mm | 0.2 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06692163-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent also prints these spaces for other positions, mostly close focus. Only the first column
  is used here: d2 = 8.403, 1; d5 = 3.64, 11.043.
- Stop: the pupil is at the observer's eye, 23 behind surface 9 as printed in the patent. The lens
  is traced towards the eye with parallel light, so this place is not used.
- Aperture: the text prints a pupil diameter of 8. It is the pupil at the observer's eye. The lens
  is traced towards the eye with parallel light, so this value is not used.
