# Endoscope objective, 5 elements, 1 mm

- lens: US5587839A/embodiment-2
- source: US5587839A
- example: Embodiment 2, in text.md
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

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Objective lens system for
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.0195 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.313 | 1.8155 / 44.4 | element 1 |
| 2 | 0.551 | 0.251 | air |  |
| 3 | 2.307 | 0.791 | 1.80518 / 25.4 | element 2 |
| 4 | infinity | 0.039 | air |  |
| 5 | infinity | 0.658 | 1.713 / 53.9 | element 3 |
| 6 | -1.082 | 0.18 | air |  |
| 7 | infinity | 0.822 | 1.62041 / 60.3 | element 4 |
| 8 | -0.826 | 0.313 | 1.80518 / 25.4 | element 5 |
| 9 | -1.601 | 0.392 | air |  |
| 10 | infinity | 2.506 | 1.51633 / 64.1 |  |
| 11 | infinity | -0.142544 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: it stands between the second and the third lens element.
