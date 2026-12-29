# Endoscope objective, 5 elements, 1 mm, f/3.68

- lens: US6956703B2/embodiment-2
- source: US6956703B2
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.68
- half_field_deg: 57.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Corporation from the patent "Objective lens for endoscope". It has
5 elements with spherical surfaces only. The focal length is 1 mm at f/3.68, with a half field of
57.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3639 | 1.883 / 40.76 | element 1 |
| 2 | 0.8407 | 0.5277 | air |  |
| 3 | 2.4321 | 0.9099 | 1.514 / 75 | element 2 |
| 4 | infinity | 0.0546 | air | stop |
| 5 | infinity | 1.4194 | 1.7725 / 49.6 | element 3 |
| 6 | -1.8361 | 0.2184 | air |  |
| 7 | 2.7328 | 1.3648 | 1.72916 / 54.68 | element 4 |
| 8 | -1.2793 | 0.4549 | 1.84666 / 23.78 | element 5 |
| 9 | -11.569 | 0.5699 | air |  |
| 10 | infinity | 0.7279 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.427099 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 57.5 deg | 0.87 | mm | 0.0174 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
