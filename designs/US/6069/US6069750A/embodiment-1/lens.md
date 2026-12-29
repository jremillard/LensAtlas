# Eyepiece, 5 elements, 20 mm

- lens: US6069750A/embodiment-1
- source: US6069750A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Fuji Photo Optical Co., Ltd. from the patent "Wide-field eyepiece". It has 5 elements
with spherical surfaces only. The focal length is 20 mm.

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
| 1 | -46.757 | 2.422 | 1.78471 / 25.7 | element 1 |
| 2 | 40.2 | 2.222 | air |  |
| 3 | 86.374 | 9.962 | 1.6968 / 55.5 | element 2 |
| 4 | -24.423 | 0.269 | air |  |
| 5 | 31.459 | 11.742 | 1.6204 / 60.3 | element 3 |
| 6 | -30.044 | 2.422 | 1.78471 / 25.7 | element 4 |
| 7 | -179.985 | 0.269 | air |  |
| 8 | 44.525 | 5.262 | 1.6968 / 55.5 | element 5 |
| 9 | -214.599 | 16.6289 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06069750-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: thickness of surface 7: 0.269 here, 0.2698 there.
- Stop: the pupil is at the observer's eye, 18.504 behind surface 9 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Field: the patent gives a half angle of 32.5 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
- Aperture: the patent gives F-number 4.75. It belongs to the pupil at the observer's eye. The lens
  is traced towards the eye with parallel light, so this value is not used.
