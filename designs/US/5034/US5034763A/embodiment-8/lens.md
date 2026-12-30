# Viewfinder, 4 elements, 27.262 mm

- lens: US5034763A/embodiment-8
- source: US5034763A
- example: Embodiment 8, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 27.262
- f_number: not given
- half_field_deg: 24.7
- wavelength_um: 0.5876
- reading: program

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Viewfinder optical system". It has 4
elements with spherical surfaces only. The focal length is 27.262 mm, with a half field of 24.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 24.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.61 | 42.9982 | 1.49216 / 57.5 | element 1 |
| 2 | infinity | 2.1768 | air |  |
| 3 | 9.7993 | 2.5 | 1.49216 / 57.5 | element 2 |
| 4 | 59.584 | 0.5 | air |  |
| 5 | 500 | 1.5 | 1.49216 / 57.5 | element 3 |
| 6 | 300 | 0.2 | air |  |
| 7 | 9.5324 | 2 | 1.49216 / 57.5 | element 4 |
| 8 | 7.297 | 13.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.262 | mm | 0.109 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The field is the one the patent names for the invention as a whole, not next to the table.
