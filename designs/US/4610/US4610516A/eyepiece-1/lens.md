# Eyepiece, 2 elements, 22.897 mm

- lens: US4610516A/eyepiece-1
- source: US4610516A
- example: Eyepiece 1, in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.897
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Photographic lens system for endoscopes".
It has 2 elements with spherical surfaces only. The focal length is 22.897 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.633 | 0.87 | 1.78472 / 25.71 | element 1 |
| 2 | 11 | 1.82 | 1.66672 / 48.32 | element 2 |
| 3 | -21.474 | 2 | air |  |
| 4 | infinity | 1 | 1.51633 / 64.15 |  |
| 5 | infinity | 19.633223 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.897 | mm | 0.0916 | printed | lens table of Eyepiece 1 in text.md |

## Printed but not compared

- The numerical aperture on the object side 0.0987 and the magnification 38.801, positive: a virtual
  image. That needs an object 21.300 in front of surface 1.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The table runs from the relay image to the eye. The object is taken at infinity here, so it is a
  check of the focal length only.
