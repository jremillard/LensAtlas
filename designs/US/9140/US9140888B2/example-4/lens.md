# Endoscope objective, 5 elements, 1 mm, f/5.6

- lens: US9140888B2/example-4
- source: US9140888B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 89.9
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by HOYA CORPORATION from the patent "Objective lens for endoscope, and
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/5.6, with
a half field of 89.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 89.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.405 | 0.51 | 1.883 / 40.8 | element 1 |
| 2 | 0.897 | 0.689 | air |  |
| 3 | infinity | 0.921 | 1.92286 / 18.9 | element 2 |
| 4 | -4.052 | 0.056 | air |  |
| 5 | infinity | 0.086 | air | stop |
| 6 | -2.691 | 1.319 | 1.7725 / 49.6 | element 3 |
| 7 | -1.518 | 0.138 | air |  |
| 8 | 4.086 | 0.324 | 1.92286 / 18.9 | element 4 |
| 9 | 1.5 | 1.405 | 1.6968 / 55.5 | element 5 |
| 10 | -3.455 | 0.949 | air |  |
| 11 | infinity | 1.081 | 1.51633 / 64.1 |  |
| 12 | infinity | 0.324 | 1.51 / 64.1 |  |
| 13 | infinity | -0.033974 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints a magnification of -0.086, so its object is near. The distance of the object is
  not printed.
