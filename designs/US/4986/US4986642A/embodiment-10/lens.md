# Endoscope objective, 7 elements, 1 mm, f/7.3

- lens: US4986642A/embodiment-10
- source: US4986642A
- example: Embodiment 10, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 7.3
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes and image pickup system equipped with said objective lens system". It has 7 elements with
spherical surfaces only. The focal length is 1 mm at f/7.3, with a half field of 35.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0982 | 1.883 / 40.78 | element 1 |
| 2 | 0.4371 | 0.0983 | air |  |
| 3 | infinity | 0.0982 | 1.51633 / 64.15 |  |
| 4 | infinity | 0.0196 | air |  |
| 5 | 1.3851 | 0.157 | 1.84666 / 23.78 | element 2 |
| 6 | -1.9631 | 0.0982 | 1.51633 / 64.15 | element 3 |
| 7 | 63.9503 | 0.4464 | air |  |
| 8 | infinity | 0.002 | air | stop |
| 9 | 1.6143 | 0.0982 | 1.51633 / 64.15 | element 4 |
| 10 | -0.578 | 0.0982 | 1.68893 / 31.08 | element 5 |
| 11 | -0.7627 | 0.0196 | air |  |
| 12 | 1.5267 | 0.157 | 1.51633 / 64.15 | element 6 |
| 13 | -0.7404 | 0.1178 | air |  |
| 14 | -0.5354 | 0.1178 | 1.84666 / 23.78 | element 7 |
| 15 | -2.5284 | 0.0785 | air |  |
| 16 | infinity | 0.5889 | 1.51633 / 64.15 |  |
| 17 | infinity | 1.6686 | 1.68893 / 31.08 |  |
| 18 | infinity | 0.2945 | 1.51633 / 64.15 |  |
| 19 | infinity | -0.175717 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
