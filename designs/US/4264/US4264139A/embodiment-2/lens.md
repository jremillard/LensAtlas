# Reproduction lens, 4 elements, 1 mm, f/4

- lens: US4264139A/embodiment-2
- source: US4264139A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Lens system for facsimile". It has
4 elements with spherical surfaces only. The focal length is 1 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5134 | 0.1252 | 1.64852 / 53.2 | element 1 |
| 2 | infinity | 0.1247 | air |  |
| 3 | -0.5046 | 0.0252 | 1.5927 / 35.29 | element 2 |
| 4 | 0.3731 | 0.0883 | air |  |
| 5 | 2.4257 | 0.0247 | 1.53172 / 48.9 | element 3 |
| 6 | 0.4821 | 0.1033 | 1.6935 / 53.23 | element 4 |
| 7 | -0.436 | 0.9287 | air |  |
| 8 | infinity | 0.0243 | 1.51633 / 64.15 |  |
| 9 | infinity | -0.10405 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -0.3581 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
