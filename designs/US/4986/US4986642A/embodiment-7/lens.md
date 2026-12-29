# Endoscope objective, 6 elements, 1 mm, f/8

- lens: US4986642A/embodiment-7
- source: US4986642A
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 8
- half_field_deg: 39.05
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes and image pickup system equipped with said objective lens system". It has 6 elements with
spherical surfaces only. The focal length is 1 mm at f/8, with a half field of 39.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1124 | 1.883 / 40.78 | element 1 |
| 2 | 0.3826 | 0.1566 | air |  |
| 3 | 0.7213 | 0.3147 | 1.72825 / 28.46 | element 2 |
| 4 | -0.5618 | 0.0899 | 1.72916 / 54.68 | element 3 |
| 5 | 1.729 | 0.2885 | air |  |
| 6 | infinity | 0.0225 | air | stop |
| 7 | 1.9806 | 0.1798 | 1.51633 / 64.15 | element 4 |
| 8 | -0.621 | 0.0225 | air |  |
| 9 | 1.4344 | 0.2247 | 1.51633 / 64.15 | element 5 |
| 10 | -0.8141 | 0.0718 | air |  |
| 11 | -0.5977 | 0.1124 | 1.84666 / 23.78 | element 6 |
| 12 | -2.1423 | 0.2247 | air |  |
| 13 | infinity | 0.6742 | 1.51633 / 64.15 |  |
| 14 | infinity | 1.9101 | 1.68893 / 31.08 |  |
| 15 | infinity | 0.1348 | 1.51633 / 64.15 |  |
| 16 | infinity | -0.153791 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
