# Endoscope objective, 5 elements, 1 mm

- lens: US4037938A/embodiment-8
- source: US4037938A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 5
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
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 3. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.763 | 0.28 | 1.51633 / 64.15 | element 1 |
| 2 | 0.58 | 1.18 | air |  |
| 3 | -2.817 | 0.48 | 1.6968 / 55.52 | element 2 |
| 4 | -1.43 | 0.6 | air |  |
| 5 | 7.885 | 0.48 | 1.6968 / 55.52 | element 3 |
| 6 | -2.338 | 0.08 | air |  |
| 7 | 3.122 | 0.8 | 1.6968 / 55.52 | element 4 |
| 8 | -1.136 | 0.28 | 1.78472 / 25.71 | element 5 |
| 9 | 17.369 | 1.328547 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is in front of the rear group, preferably near its first surface. The
  distance is not printed.
