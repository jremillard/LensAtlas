# Endoscope objective, 7 elements, 1 mm, f/4.82

- lens: US5050974A/embodiment-2
- source: US5050974A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.82
- half_field_deg: 66.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/4.82, with a half
field of 66.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2987 | 1.883 / 40.78 | element 1 |
| 2 | 0.492 | 0.221 | air |  |
| 3 | 30.2837 | 0.2747 | 1.84666 / 23.78 | element 2 |
| 4 | -1.1561 | 0.0597 | air |  |
| 5 | infinity | 0.1016 | air | stop |
| 6 | -4.1194 | 0.1792 | 1.80518 / 25.43 | element 3 |
| 7 | 2.147 | 0.4779 | 1.51633 / 64.15 | element 4 |
| 8 | -0.7172 | 0.1135 | air |  |
| 9 | -46.569 | 0.1553 | 1.84666 / 23.78 | element 5 |
| 10 | 1.264 | 0.7168 | 1.51633 / 64.15 | element 6 |
| 11 | -1.7141 | 0.1254 | air |  |
| 12 | infinity | 0.2389 | 1.51633 / 64.15 |  |
| 13 | infinity | 0.4182 | 1.52 / 74 |  |
| 14 | infinity | 0.2389 | 1.51633 / 64.15 |  |
| 15 | infinity | 0.0896 | air |  |
| 16 | 2.3145 | 0.7168 | 1.53172 / 48.9 | element 7 |
| 17 | -8.4075 | 0.6094 | air |  |
| 18 | infinity | 1.1171 | 1.54869 / 45.55 |  |
| 19 | infinity | 0.2389 | 1.51633 / 64.15 |  |
| 20 | infinity | -0.157817 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 66.5 deg | 0.9857 | mm | 0.0197 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
