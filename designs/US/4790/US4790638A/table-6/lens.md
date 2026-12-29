# Projection lens, 5 elements, 1 mm, f/4

- lens: US4790638A/table-6
- source: US4790638A
- example: Table 6, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Minolta Camera Kabushiki Kaisha from the patent "Lens system for projecting
images of microfilm". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/4, with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.215 | 0.07 | 1.4952 / 79.74 | element 1 |
| 2 | 28.08 | 0.019 | air |  |
| 3 | -0.811 | 0.062 | 1.78472 / 25.75 | element 2 |
| 4 | -3.041 | 0.01 | air |  |
| 5 | infinity | 0.1 | air | stop |
| 6 | 0.698 | 0.086 | 1.721 / 33.4 | element 3 |
| 7 | -1.255 | 0.047 | air |  |
| 8 | -0.165 | 0.025 | 1.834 / 37.05 | element 4 |
| 9 | 4.584 | 0.138 | air |  |
| 10 | 0.978 | 0.085 | 1.67339 / 29.25 | element 5 |
| 11 | -0.874 | 0.240006 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that the stop may be on the front side of the third lens component. Surface 5
  is the plane there.
- The table ends with a glass plate, 0.075 thick (index 1.5168, Abbe number 64.12), between surface
  11 and the image. The distance to it is not printed, so it is left out here.
