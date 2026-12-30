# Endoscope objective, 4 elements, 1 mm, f/5.53

- lens: US5175650A/embodiment-8
- source: US5175650A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.53
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1 mm at f/5.53,
with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5223 | 1.51633 / 64.15 | element 1 |
| 2 | 0.6521 | 0.4311 | air |  |
| 3 | infinity | 1.0793 | 1.51633 / 64.15 |  |
| 4 | infinity | 0.1871 | air | stop |
| 5 | -2.8407 | 0.9761 | 1.883 / 40.78 | element 2 |
| 6 | -1.712 | 0.1742 | air |  |
| 7 | 2.7683 | 0.5818 | 1.84666 / 23.78 | element 3 |
| 8 | 1.2503 | 1.532 | 1.58913 / 60.97 | element 4 |
| 9 | -1.9698 | 0.1741 | air |  |
| 10 | infinity | 0.6093 | 1.51633 / 64.15 |  |
| 11 | infinity | 0.5223 | air |  |
| 12 | infinity | 1.7409 | 1.51633 / 64.15 |  |
| 13 | infinity | -0.060515 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
