# Endoscope objective, 6 elements, 1 mm, f/8

- lens: US4986642A/embodiment-8
- source: US4986642A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 8
- half_field_deg: 35.55
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes and image pickup system equipped with said objective lens system". It has 6 elements with
spherical surfaces only. The focal length is 1 mm at f/8, with a half field of 35.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.099 | 1.883 / 40.78 | element 1 |
| 2 | 0.3364 | 0.1384 | air |  |
| 3 | 0.7525 | 0.2178 | 1.72825 / 28.46 | element 2 |
| 4 | -0.5937 | 0.0792 | 1.72916 / 54.68 | element 3 |
| 5 | -6.6363 | 0.2001 | air |  |
| 6 | infinity | 0.0198 | air | stop |
| 7 | 8.9097 | 0.1584 | 1.51633 / 64.15 | element 4 |
| 8 | -0.5278 | 0.0198 | air |  |
| 9 | 1.4245 | 0.1979 | 1.51633 / 64.15 | element 5 |
| 10 | -0.7237 | 0.0771 | air |  |
| 11 | -0.5271 | 0.099 | 1.84666 / 23.78 | element 6 |
| 12 | -2.0374 | 0.0792 | air |  |
| 13 | infinity | 0.5937 | 1.51633 / 64.15 |  |
| 14 | infinity | 1.6822 | 1.68893 / 31.08 |  |
| 15 | infinity | 0.2969 | 1.51633 / 64.15 |  |
| 16 | infinity | -0.178358 | air | to the image |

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
