# Eyepiece, 6 elements, 25 mm

- lens: US4497546A/embodiment-1
- source: US4497546A
- example: Embodiment 1 in text.md
- type: eyepiece
- elements: 6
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

An eyepiece by Olympus Optical Co., Ltd. from the patent "Wide-field eyepiece". It has 6 elements
with spherical surfaces only. The focal length is 25 mm.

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
| 1 | -139.822 | 2.3 | 1.56873 / 63.16 | element 1 |
| 2 | 22.85 | 7.2 | 1.70154 / 41.24 | element 2 |
| 3 | -64.729 | 21.29 | air |  |
| 4 | -29.247 | 3 | 1.76182 / 26.52 | element 3 |
| 5 | 21.633 | 9.8 | 1.56873 / 63.16 | element 4 |
| 6 | -28.463 | 1.3 | air |  |
| 7 | 47.518 | 4 | 1.64 / 60.09 | element 5 |
| 8 | -74.266 | 0.2 | air |  |
| 9 | 21.33 | 4.51 | 1.804 / 46.57 | element 6 |
| 10 | 49.878 | 16.3089 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 25 | mm | 0.1 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US04497546-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- Stop: the pupil is at the observer's eye, 19.44 behind surface 10 as printed in the patent. The
  lens is traced towards the eye with parallel light, so this place is not used.
- Field: the patent prints a field number of 26.5, the diameter of the image in front of the
  eyepiece. The lens is traced towards the eye with parallel light, so this value is not used.
