# Optical disc lens or collimator, 6 elements, 1 mm

- lens: US4073575A/embodiment-2
- source: US4073575A
- example: Embodiment 2, in text.md
- type: optical disc lens or collimator
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.4416
- reading: program
- magnification: 0.025

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Objective for video
disks". It has 6 elements with spherical surfaces only. The focal length is 1 mm, at a magnification
of 0.025.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The index is at 0.4416 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at a distance of 38.956 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1516 | 0.1648 | 1.69827 / 32.1 | element 1 |
| 2 | 0.8888 | 0.1648 | air |  |
| 3 | 1.2917 | 0.4193 | 1.52564 / 64.1 | element 2 |
| 4 | -3.1101 | 0.1648 | air |  |
| 5 | -1.2055 | 0.1502 | 1.69827 / 32.1 | element 3 |
| 6 | 129.5733 | 0.022 | air |  |
| 7 | 9.9354 | 0.445 | 1.49549 / 70.1 | element 4 |
| 8 | -1.1665 | 0.5127 | air |  |
| 9 | 0.9092 | 0.3113 | 1.49549 / 70.1 | element 5 |
| 10 | 2.1511 | 0.1135 | air |  |
| 11 | 0.4547 | 0.2985 | 1.52564 / 64.1 | element 6 |
| 12 | 1.1978 | 0.273 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.025 |  | 0.0005 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
