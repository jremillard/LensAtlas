# Endoscope objective, 5 elements, 1 mm, f/3.65

- lens: US6956703B2/embodiment-11
- source: US6956703B2
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.65
- half_field_deg: 65.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Corporation from the patent "Objective lens for endoscope". It has
5 elements with spherical surfaces only. The focal length is 1 mm at f/3.65, with a half field of
65.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3917 | 1.883 / 40.76 | element 1 |
| 2 | 0.8657 | 0.4896 | air |  |
| 3 | 4.5973 | 0.8813 | 1.51633 / 64.14 | element 2 |
| 4 | infinity | 0.5876 | 1.52287 / 59.89 |  |
| 5 | infinity | 0.0588 | air | stop |
| 6 | infinity | 0.9947 | 1.883 / 40.76 | element 3 |
| 7 | -1.9516 | 0.0588 | air |  |
| 8 | infinity | 1.1751 | 1.518 / 75 |  |
| 9 | infinity | 0.0588 | air |  |
| 10 | 3.029 | 1.1751 | 1.72916 / 54.68 | element 4 |
| 11 | -1.4244 | 0.3917 | 1.84666 / 23.78 | element 5 |
| 12 | -10.1498 | 0.6724 | air |  |
| 13 | infinity | 0.7834 | 1.883 / 40.76 |  |
| 14 | infinity | 0.481564 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 11 in text.md |
| ih | image height of the chief ray, magnitude | 65.5 deg | 0.94 | mm | 0.0188 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
