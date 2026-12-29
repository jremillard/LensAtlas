# Endoscope objective, 5 elements, 1 mm, f/3.67

- lens: US6956703B2/embodiment-6
- source: US6956703B2
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.67
- half_field_deg: 57.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Corporation from the patent "Objective lens for endoscope". It has
5 elements with spherical surfaces only. The focal length is 1 mm at f/3.67, with a half field of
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
| 1 | infinity | 0.364 | 1.883 / 40.76 | element 1 |
| 2 | 0.8044 | 0.5096 | air |  |
| 3 | 2.0164 | 0.9099 | 1.514 / 75 | element 2 |
| 4 | infinity | 0.0546 | air | stop |
| 5 | infinity | 0.2184 | air |  |
| 6 | infinity | 1.0919 | 1.883 / 40.76 | element 3 |
| 7 | -2.0164 | 0.2184 | air |  |
| 8 | 2.9864 | 1.3649 | 1.755 / 52.32 | element 4 |
| 9 | -1.3467 | 0.4004 | 1.92286 / 18.9 | element 5 |
| 10 | -9.0901 | 0.6733 | air |  |
| 11 | infinity | 0.7279 | 1.883 / 40.76 |  |
| 12 | infinity | 0.425519 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| ih | image height of the chief ray, magnitude | 57.5 deg | 0.87 | mm | 0.0174 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
