# Reproduction lens, 10 elements, 1 mm

- lens: US4200352A/embodiment-1
- source: US4200352A
- example: Embodiment 1, in text.md
- type: reproduction lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- numerical_aperture: 0.3
- half_field_deg: not given
- wavelength_um: 0.365
- reading: program

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Lens system for micro film". It
has 10 elements with spherical surfaces only. The focal length is 1 mm, with a numerical aperture of
0.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.365 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.6. The patent prints the
  numerical aperture, 0.3, and no F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6944 | 0.2531 | 1.65306 / 60.2 | element 1 |
| 2 | -7.995 | 0.0027 | air |  |
| 3 | 0.9213 | 0.2268 | 1.75176 / 51.3 | element 2 |
| 4 | 1.5006 | 0.0757 | air |  |
| 5 | 12.8265 | 0.1209 | 1.52619 / 64 | element 3 |
| 6 | 0.4699 | 0.2956 | air |  |
| 7 | -0.4592 | 0.0947 | 1.80878 / 47.4 | element 4 |
| 8 | 4.9587 | 0.3022 | 1.65306 / 60.2 | element 5 |
| 9 | -0.7641 | 0.0039 | air |  |
| 10 | 2.6951 | 0.0757 | 1.69992 / 32.1 | element 6 |
| 11 | 0.9254 | 0.3022 | 1.65306 / 60.2 | element 7 |
| 12 | -1.2079 | 0.0037 | air |  |
| 13 | 1.8887 | 0.1588 | 1.65306 / 60.2 | element 8 |
| 14 | -299.8532 | 0.0259 | air |  |
| 15 | 0.9668 | 0.189 | 1.75376 / 29.2 | element 9 |
| 16 | 0.5543 | 0.432 | 1.65306 / 60.2 | element 10 |
| 17 | 1.3012 | 0.317679 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- The magnification of 1/10. The object distance is not printed. The numerical aperture is probably
  that of the image side.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
