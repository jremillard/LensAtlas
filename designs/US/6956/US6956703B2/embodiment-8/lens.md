# Endoscope objective, 5 elements, 1 mm, f/3.67

- lens: US6956703B2/embodiment-8
- source: US6956703B2
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.67
- half_field_deg: 58
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Corporation from the patent "Objective lens for endoscope". It has
5 elements with spherical surfaces only. The focal length is 1 mm at f/3.67, with a half field of 58
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3631 | 1.883 / 40.76 | element 1 |
| 2 | 0.8024 | 0.3631 | air |  |
| 3 | 2.1189 | 0.7262 | 1.51633 / 64.14 | element 2 |
| 4 | infinity | 0.2723 | air |  |
| 5 | infinity | 0.0545 | air | stop |
| 6 | infinity | 1.4523 | 1.883 / 40.76 | element 3 |
| 7 | -1.9299 | 0.2178 | air |  |
| 8 | 2.9537 | 1.1269 | 1.72916 / 54.68 | element 4 |
| 9 | -1.3051 | 0.7 | 1.84666 / 23.78 | element 5 |
| 10 | -10.753 | 0.6789 | air |  |
| 11 | infinity | 0.7262 | 1.883 / 40.76 |  |
| 12 | infinity | 0.422097 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| ih | image height of the chief ray, magnitude | 58 deg | 0.87 | mm | 0.0174 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
