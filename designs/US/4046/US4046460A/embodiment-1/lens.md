# Optical disc lens or collimator, 5 elements, 1 mm

- lens: US4046460A/embodiment-1
- source: US4046460A
- example: Embodiment 1, in text.md
- type: optical disc lens or collimator
- elements: 5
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
disks". It has 5 elements with spherical surfaces only. The focal length is 1 mm, at a magnification
of 0.025.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 0.4416 um. The Abbe number is that of the d line (587.6 nm).

## System

- Object at a distance of 38.302 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5497 | 0.413 | 1.46654 / 67.8 | element 1 |
| 2 | -1.4234 | 0.1335 | air |  |
| 3 | -1.1452 | 0.1551 | 1.69827 / 32.1 | element 2 |
| 4 | -123.191 | 0.0703 | air |  |
| 5 | 2.1641 | 0.3968 | 1.46654 / 67.8 | element 3 |
| 6 | -2.7165 | 1.0766 | air |  |
| 7 | 0.7955 | 0.2705 | 1.46654 / 67.8 | element 4 |
| 8 | 6.0546 | 0.0252 | air |  |
| 9 | 0.3778 | 0.2777 | 1.52564 / 64.1 | element 5 |
| 10 | 0.7704 | 0.224 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.025 |  | 0.0005 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
