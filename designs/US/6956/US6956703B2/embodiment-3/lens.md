# Endoscope objective, 5 elements, 1 mm, f/3.55

- lens: US6956703B2/embodiment-3
- source: US6956703B2
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.55
- half_field_deg: 65.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Corporation from the patent "Objective lens for endoscope". It has
5 elements with spherical surfaces only. The focal length is 1 mm at f/3.55, with a half field of
65.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3941 | 1.883 / 40.76 | element 1 |
| 2 | 0.871 | 0.6897 | air |  |
| 3 | 2.0099 | 1.1823 | 1.51633 / 64.14 | element 2 |
| 4 | infinity | 0.0591 | air | stop |
| 5 | infinity | 1.1429 | 1.883 / 40.76 | element 3 |
| 6 | -2.4681 | 0.2168 | air |  |
| 7 | 4.2177 | 1.3794 | 1.755 / 52.32 | element 4 |
| 8 | -1.4582 | 0.4335 | 1.92286 / 18.9 | element 5 |
| 9 | -3.6015 | 0.8553 | air |  |
| 10 | infinity | 0.7882 | 1.883 / 40.76 |  |
| 11 | infinity | 0.457898 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| ih | image height of the chief ray, magnitude | 65.5 deg | 0.94 | mm | 0.0188 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
