# Endoscope objective, 7 elements, 1 mm, f/3.01

- lens: US4806001A/embodiment-13
- source: US4806001A
- example: Embodiment 13, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.01
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 7 elements with spherical surfaces only. The focal length is 1 mm at f/3.01, with a half field
of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.9912 | 0.375 | 1.883 / 40.78 | element 1 |
| 2 | 0.9537 | 0.525 | air |  |
| 3 | 3.7795 | 0.225 | 1.883 / 40.78 | element 2 |
| 4 | 2.2136 | 1.1585 | air |  |
| 5 | 2.5094 | 0.4591 | 1.72825 / 28.46 | element 3 |
| 6 | -3.745 | 0.1125 | air |  |
| 7 | infinity | 0.3134 | air | stop |
| 8 | 4.7584 | 0.7459 | 1.58913 / 60.97 | element 4 |
| 9 | -0.8785 | 0.3 | 1.80518 / 25.43 | element 5 |
| 10 | -2.0123 | 0.4069 | air |  |
| 11 | 5.0897 | 0.525 | 1.6583 / 57.33 | element 6 |
| 12 | -4.6412 | 0.3298 | air |  |
| 13 | -1.4135 | 0.225 | 1.80518 / 25.43 | element 7 |
| 14 | -3.4758 | 0.0088 | air |  |
| 15 | infinity | 0.075 | 1.51633 / 64.15 |  |
| 16 | infinity | 0.75 | air |  |
| 17 | infinity | 0.375 | 1.51633 / 64.15 |  |
| 18 | infinity | -0.097087 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 13 in text.md |
| ih | image height of the chief ray, magnitude | 70.0 deg | 1.197 | mm | 0.0239 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives another value than this: `ih` (calculated 1.15954). The
  patent means something else, or the number was misread.
- The patent does not print the object distance. The image of an object at infinity falls inside the
  last glass plate. It would fall on the last surface, where the fiber bundle touches, for an object
  9.6 in front of surface 1.
