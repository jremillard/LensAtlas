# Endoscope objective, 5 elements, 1 mm, f/3.68

- lens: US6956703B2/embodiment-9
- source: US6956703B2
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.68
- half_field_deg: 58.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Corporation from the patent "Objective lens for endoscope". It has
5 elements with spherical surfaces only. The focal length is 1 mm at f/3.68, with a half field of
58.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3693 | 1.883 / 40.76 | element 1 |
| 2 | 0.8161 | 0.6093 | air |  |
| 3 | 3.763 | 1.2002 | 1.51633 / 64.14 | element 2 |
| 4 | infinity | 0.0554 | air | stop |
| 5 | infinity | 1.3848 | 1.883 / 40.76 | element 3 |
| 6 | -2.2449 | 0.1662 | air |  |
| 7 | 4.1581 | 1.1078 | 1.755 / 52.32 | element 4 |
| 8 | -1.3663 | 0.4062 | 1.84666 / 23.78 | element 5 |
| 9 | -6.4729 | 0.1477 | air |  |
| 10 | infinity | 1.1078 | 1.494 / 75 |  |
| 11 | infinity | 0.541 | air |  |
| 12 | infinity | 0.7386 | 1.883 / 40.76 |  |
| 13 | infinity | 0.431442 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| ih | image height of the chief ray, magnitude | 58.5 deg | 0.88 | mm | 0.0176 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
