# Endoscope objective, 5 elements, 1 mm, f/3.66

- lens: US6956703B2/embodiment-5
- source: US6956703B2
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.66
- half_field_deg: 57.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Corporation from the patent "Objective lens for endoscope". It has
5 elements with spherical surfaces only. The focal length is 1 mm at f/3.66, with a half field of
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
| 1 | infinity | 0.3592 | 1.883 / 40.76 | element 1 |
| 2 | 0.8188 | 0.5567 | air |  |
| 3 | 1.5696 | 1.1562 | 1.514 / 75 | element 2 |
| 4 | infinity | 0.0539 | air | stop |
| 5 | infinity | 1.2571 | 1.883 / 40.76 | element 3 |
| 6 | -2.6256 | 0.2155 | air |  |
| 7 | 2.6054 | 1.4367 | 1.755 / 52.32 | element 4 |
| 8 | -1.329 | 0.449 | 1.92286 / 18.9 | element 5 |
| 9 | -5.1462 | 0.5397 | air |  |
| 10 | infinity | 0.7184 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.404791 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| ih | image height of the chief ray, magnitude | 57.5 deg | 0.86 | mm | 0.0172 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
