# Camera lens, 3 elements, 195.02 mm

- lens: US9383565B2/embodiment-2
- source: US9383565B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195.02
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Carl Zeiss Microscopy GmbH from the patent "Tube shield lens unit". It has 3
elements with spherical surfaces only. The focal length is 195.02 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 180 | air |  |
| 2 | 286.521 | 4.2 | 1.5 / 66.8 | element 1 |
| 3 | -196.674 | 0.6 | air |  |
| 4 | 85.3597 | 3.98 | 1.652 / 33.6 | element 2 |
| 5 | 52.7051 | 4.63 | 1.489 / 70.2 | element 3 |
| 6 | 122.325 | 182.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195.02 | mm | 0.78 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
