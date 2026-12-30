# Endoscope objective, 6 elements, 1 mm, f/5.6

- lens: US9140888B2/example-3
- source: US9140888B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 97.2
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by HOYA CORPORATION from the patent "Objective lens for endoscope, and
endoscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/5.6, with
a half field of 97.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 97.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.942 | 0.515 | 1.883 / 40.8 | element 1 |
| 2 | 0.834 | 0.565 | air |  |
| 3 | infinity | 1.027 | 1.92286 / 18.9 | element 2 |
| 4 | -5.772 | 0.005 | air |  |
| 5 | infinity | 0.103 | air | stop |
| 6 | -1.808 | 0.965 | 1.72916 / 54.7 | element 3 |
| 7 | -1.396 | 0.057 | air |  |
| 8 | 25.359 | 0.582 | 1.51633 / 64.1 | element 4 |
| 9 | -4.759 | 0.057 | air |  |
| 10 | 3.379 | 0.343 | 1.92286 / 18.9 | element 5 |
| 11 | 1.543 | 1.44 | 1.72916 / 54.7 | element 6 |
| 12 | -5.612 | 0.636 | air |  |
| 13 | infinity | 1.144 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.343 | 1.51 / 64.1 |  |
| 15 | infinity | -0.031563 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints a magnification of -0.082, so its object is near. The distance of the object is
  not printed.
