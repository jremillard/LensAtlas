# Camera lens, 8 elements, 74 mm

- lens: US7126761B2/embodiment-1
- source: US7126761B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 74
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom optical system". It has 8 elements
with spherical surfaces only. The focal length is 74 mm.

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
| 1 | 53.61710222 | 5.15352709 | 1.751118 / 32.0203 | element 1 |
| 2 | -55.3882785 | 7.45299917 | air |  |
| 3 | -29.4021317 | 3 | 1.744823 / 28.0118 | element 2 |
| 4 | 153.3705502 | 6.1793 | air |  |
| 5 | 38.00839083 | 6.03659406 | 1.491871 / 69.9199 | element 3 |
| 6 | -165.678943 | 2.20140471 | air |  |
| 7 | 60.23046648 | 3 | 1.638997 / 34.5361 | element 4 |
| 8 | 29.8716607 | 6.0118 | air |  |
| 9 | -60.6051538 | 3 | 1.755201 / 27.5795 | element 5 |
| 10 | 168.0378757 | 9.16794612 | air |  |
| 11 | 4400.600764 | 7.80822089 | 1.62041 / 60.3236 | element 6 |
| 12 | -42.2103158 | 0.1 | air |  |
| 13 | 114.0586817 | 6.38130649 | 1.724122 / 46.4918 | element 7 |
| 14 | -115.481562 | 16.5857 | air |  |
| 15 | -109 | 3 | 1.755201 / 27.5795 | element 8 |
| 16 | -259.447529 | 15.4912 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 74 | mm | 0.296 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
