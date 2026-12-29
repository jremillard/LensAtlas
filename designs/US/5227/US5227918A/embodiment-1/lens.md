# Eyepiece, 6 elements, 1 mm

- lens: US5227918A/embodiment-1
- source: US5227918A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Wide field eyepiece lens system". It has 6
elements with spherical surfaces only. The focal length is 1 mm.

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
| 1 | -1.5061 | 0.08 | 1.60342 / 38.01 | element 1 |
| 2 | 1.8615 | 0.1754 | air |  |
| 3 | -2.9414 | 0.1202 | 1.7552 / 27.51 | element 2 |
| 4 | 1.4799 | 0.3304 | 1.60311 / 60.7 | element 3 |
| 5 | -1.0382 | 0.012 | air |  |
| 6 | 1.2453 | 0.332 | 1.6935 / 50.81 | element 4 |
| 7 | -2.4484 | 0.012 | air |  |
| 8 | 1.0943 | 0.36 | 1.60311 / 60.7 | element 5 |
| 9 | -0.9415 | 0.1275 | 1.7495 / 35.27 | element 6 |
| 10 | 1.3548 | 0.8739 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05227918-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 0.9354 behind surface 10 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Field: the plots of the patent run up to a half angle of 21.8 degrees. It is the apparent field at
  the observer's eye. The lens is traced towards the eye with parallel light, so this value is not
  used.
