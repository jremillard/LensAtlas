# Endoscope objective, 4 elements, 1 mm, f/6.07

- lens: US5175650A/embodiment-7
- source: US5175650A
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.07
- half_field_deg: 48
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1 mm at f/6.07,
with a half field of 48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4484 | 1.51633 / 64.15 | element 1 |
| 2 | 0.6543 | 0.3906 | air |  |
| 3 | infinity | 0.9268 | 1.51633 / 64.15 |  |
| 4 | infinity | 0.1504 | air | stop |
| 5 | -2.594 | 0.7961 | 1.883 / 40.78 | element 2 |
| 6 | -1.3698 | 0.1495 | air |  |
| 7 | 2.8985 | 0.5105 | 1.84666 / 23.78 | element 3 |
| 8 | 1.2075 | 1.3163 | 1.58913 / 60.97 | element 4 |
| 9 | -1.9538 | 0.1495 | air |  |
| 10 | infinity | 0.5232 | 1.51633 / 64.15 |  |
| 11 | infinity | 0.4683 | air |  |
| 12 | infinity | 1.4948 | 1.51633 / 64.15 |  |
| 13 | infinity | -0.070618 | air | to the image |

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
