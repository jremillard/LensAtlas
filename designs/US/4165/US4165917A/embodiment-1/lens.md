# Endoscope objective, 5 elements, 2.197 mm

- lens: US4165917A/embodiment-1
- source: US4165917A
- example: Embodiment 1 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.197
- half_field_deg: 27.24
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for endoscopes". It
has 5 elements with spherical surfaces only. The focal length is 2.197 mm, with a half field of
27.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 27.24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.31 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.55 | air |  |
| 3 | infinity | 0.44 | 1.78831 / 47.39 | element 1 |
| 4 | 0.855 | 0.4 | air |  |
| 5 | -8.242 | 0.8 | 1.691 / 54.71 | element 2 |
| 6 | 3.001 | 6.002 | 1.62588 / 35.7 | element 3 |
| 7 | -3.001 | 0.4 | air |  |
| 8 | 14.319 | 2 | 1.62041 / 60.27 | element 4 |
| 9 | -2.382 | 0.5 | 1.78472 / 25.71 | element 5 |
| 10 | -9.65 | 11.62464 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.197 | mm | 0.00879 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints one table for the whole endoscope: the objective (surfaces 1 to 10), the relay
  lenses and the eyepiece. This lens is the objective alone. The relay lens is a lens of its own.
- The text of the patent prints r10 = 9.65. It is -9.65: only this gives the printed focal length of
  2.197.
- In use surface 2 and the cover glass are tilted for oblique viewing. The table prints no angle.
- The patent calls the focal length used here "fo". It prints Po = -0.369 for the Petzval sum; the
  table gives -0.396.
- The patent prints 1.025 for the image height. The place of the stop is not printed, so it is not
  compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
