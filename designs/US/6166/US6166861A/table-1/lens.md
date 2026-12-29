# Eyepiece, 5 elements, 20 mm

- lens: US6166861A/table-1
- source: US6166861A
- example: Table 1 in text.md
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

An eyepiece by Fuji Photo Optical Co., Ltd. from the patent "Wide-angle eyepiece lens". It has 5
elements with spherical surfaces only. The focal length is 20 mm, with an apparent half field of
32.5 degrees.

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
| 1 | -141.075 | 4.967 | 1.58913 / 61.2 | element 1 |
| 2 | -24.089 | 3.368 | air |  |
| 3 | -35.537 | 2.396 | 1.78472 / 25.4 | element 2 |
| 4 | 30.822 | 0 | air |  |
| 5 | 30.822 | 8.048 | 1.58913 / 61.2 | element 3 |
| 6 | -30.822 | 0.516 | air |  |
| 7 | 50.228 | 4.287 | 1.58913 / 61.2 | element 4 |
| 8 | -151.866 | 0.516 | air |  |
| 9 | 23.117 | 5.549 | 1.58913 / 61.2 | element 5 |
| 10 | infinity | 14.3261 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06166861-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Aperture: the plots of the patent are labelled F/4.00. It is the pupil at the observer's eye. The
  lens is traced towards the eye with parallel light, so this value is not used.
- Field: the patent gives a half angle of 32.5 degrees. It is the apparent field at the observer's
  eye. The lens is traced towards the eye with parallel light, so this value is not used.
