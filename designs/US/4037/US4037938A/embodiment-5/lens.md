# Endoscope objective, 4 elements, 1 mm

- lens: US4037938A/embodiment-5
- source: US4037938A
- example: Embodiment 5, in text.md
- type: endoscope objective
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

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Retrofocus-type objective for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.52 | 1.51633 / 64.15 | element 1 |
| 2 | 0.93 | 0.22 | air |  |
| 3 | infinity | 3.13 | 1.83481 / 42.82 |  |
| 4 | infinity | 0.96 | air |  |
| 5 | 137.877 | 0.74 | 1.6968 / 55.62 | element 2 |
| 6 | -2.505 | 0.15 | air |  |
| 7 | 2.505 | 1.11 | 1.62041 / 60.27 | element 3 |
| 8 | -1.419 | 0.37 | 1.78472 / 25.71 | element 4 |
| 9 | -5.122 | 2.012986 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is in front of the rear group, preferably near its first surface. The
  distance is not printed.
