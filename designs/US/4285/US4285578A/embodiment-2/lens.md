# Eyepiece, 6 elements, 1 mm

- lens: US4285578A/embodiment-2
- source: US4285578A
- example: Embodiment 2, in text.md
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.225
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Photo eyepiece for endoscopes". It has 6
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.45. The patent prints the
  numerical aperture, 0.225, and no F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.44 | 1.51633 / 64.15 | prism |
| 2 | infinity | 0.719 | air |  |
| 3 | -4.7024 | 0.341 | 1.78472 / 25.71 | element 1 |
| 4 | 1.2123 | 0.302 | 1.64 / 60.09 | element 2 |
| 5 | -1.4684 | 0.016 | air |  |
| 6 | 2.8125 | 0.146 | 1.713 / 53.89 | element 3 |
| 7 | -5.3611 | 0.016 | air |  |
| 8 | 0.8105 | 0.188 | 1.713 / 53.89 | element 4 |
| 9 | 1.5196 | 0.016 | air |  |
| 10 | 0.8504 | 0.174 | 1.726 / 53.56 | element 5 |
| 11 | 2.0343 | 0.08 | 1.58267 / 46.33 | element 6 |
| 12 | 0.4323 | 0.577503 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the prism between the end of the fiber bundle and the eyepiece (r0 and r0' in
  the patent). The end of the bundle lies in front of it. The patent does not print that distance.
- The numerical aperture of 0.225 is the one at the fiber bundle. The patent also prints 2w = 5.6
  degrees and a photographing magnification of 5x.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
