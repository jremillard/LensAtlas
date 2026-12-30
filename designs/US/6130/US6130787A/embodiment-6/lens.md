# Camera lens, 4 elements, 6 mm, f/2

- lens: US6130787A/embodiment-6
- source: US6130787A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Optical system and optical module". It
has 4 elements with spherical surfaces only. The focal length is 6 mm at f/2, with a half field of
17.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.4067 | 4.5095 | 1.816 / 46.62 | element 1, stop |
| 2 | infinity | 2.7438 | 1.53172 / 48.91 | element 2 |
| 3 | 4.2264 | 3.9189 | 1.883 / 40.78 | element 3 |
| 4 | -30.4102 | 1 | 1.49216 / 57.5 | element 4 |
| 5 | infinity | -0.000041 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |
| ih | image height of the chief ray, magnitude | 17.5 deg | 1.8 | mm | 0.051 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
