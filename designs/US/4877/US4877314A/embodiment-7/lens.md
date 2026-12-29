# Endoscope objective, 7 elements, 1.07 mm, f/3.05

- lens: US4877314A/embodiment-7
- source: US4877314A
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.07
- f_number: 3.05
- half_field_deg: 4.89
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 1.07 mm at f/3.05,
with a half field of 4.89 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.892 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4206 | 0.0758 | 1.51633 / 64.15 | element 1 |
| 2 | 0.746 | 0.0489 | air |  |
| 3 | 0.4673 | 0.1223 | 1.51633 / 64.15 | element 2 |
| 4 | infinity | 0.0082 | air |  |
| 5 | infinity | 0.5153 | 1.84666 / 23.78 |  |
| 6 | infinity | 0.0163 | air | stop |
| 7 | -0.2218 | 0.0285 | 1.51633 / 64.15 | element 3 |
| 8 | 0.2218 | 0.0285 | air |  |
| 9 | infinity | 0.0408 | 1.883 / 40.78 |  |
| 10 | infinity | 0.2121 | air |  |
| 11 | infinity | 0.1321 | 1.72916 / 54.68 | element 4 |
| 12 | -0.2214 | 0.0432 | 1.84666 / 23.78 | element 5 |
| 13 | -0.3261 | 0.0122 | air |  |
| 14 | 0.4444 | 0.1623 | 1.58913 / 60.97 | element 6 |
| 15 | -0.2503 | 0.0506 | 1.84666 / 23.78 | element 7 |
| 16 | -0.5626 | 0.0528 | air |  |
| 17 | infinity | 0.0571 | 1.51633 / 64.15 |  |
| 18 | infinity | 0.001627 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.07 | mm | 0.006 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
