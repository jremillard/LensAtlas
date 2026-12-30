# Eyepiece, 4 elements, 1 mm

- lens: US4268128A/embodiment-3
- source: US4268128A
- example: Embodiment 3 and claim 4, in text.md
- type: eyepiece
- elements: 4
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

An eyepiece by Olympus Optical Co., Ltd. from the patent "Ocular of large visual field". It has 4
elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.128 | 1.72 / 43.7 | element 1 |
| 2 | -1.121 | 0.012 | air |  |
| 3 | 0.798 | 0.16 | 1.6223 / 53.2 | element 2 |
| 4 | infinity | 0.128 | air |  |
| 5 | -0.818 | 0.052 | 1.7847 / 25.7 | element 3 |
| 6 | 0.925 | 0.16 | air |  |
| 7 | 1.92 | 0.16 | 1.72 / 43.7 | element 4 |
| 8 | -0.75 | 0.571299 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A microscope eyepiece. The eye point is said to be far out, but its distance is not printed. The
  printed fA = 1.557 is the focal length of the first lens and fB = 1.743 the one of the cemented
  triplet, not an image distance. Two radii (r2, r8) are printed without their minus sign in the
  description; claim 4 has it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
