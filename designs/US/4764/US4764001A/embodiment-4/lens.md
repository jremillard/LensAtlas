# Endoscope objective, 6 elements, 1 mm

- lens: US4764001A/embodiment-4
- source: US4764001A
- example: Embodiment 4, in text.md
- type: endoscope objective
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

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Retrofocus-type objective for
an endoscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9989 | 0.1714 | 1.51633 / 64.15 | element 1 |
| 2 | 0.348 | 0.4689 | air |  |
| 3 | infinity | 0.1389 | air | stop |
| 4 | -1.2988 | 0.3433 | 1.6968 / 55.52 | element 2 |
| 5 | -0.6881 | 0.1694 | air |  |
| 6 | 52.6913 | 0.5319 | 1.6968 / 55.52 | element 3 |
| 7 | -1.871 | 0.2159 | air |  |
| 8 | 2.3843 | 0.9709 | 1.713 / 53.84 | element 4 |
| 9 | -0.8613 | 0.4555 | 1.78472 / 25.71 | element 5 |
| 10 | 1.8834 | 0.7814 | air |  |
| 11 | 1.4427 | 0.7476 | 1.51633 / 64.15 | element 6 |
| 12 | infinity | -0.534145 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
