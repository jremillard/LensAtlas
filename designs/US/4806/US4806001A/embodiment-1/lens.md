# Endoscope objective, 6 elements, 1 mm, f/3.02

- lens: US4806001A/embodiment-1
- source: US4806001A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.02
- half_field_deg: 50.46
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.02, with a half field
of 50.46 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.463 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.4097 | 0.2877 | 1.883 / 40.78 | element 1 |
| 2 | 0.7457 | 1.0472 | air |  |
| 3 | 2.0242 | 0.3049 | 1.741 / 52.68 | element 2 |
| 4 | infinity | 0.351 | air |  |
| 5 | infinity | 0.3049 | 1.741 / 52.68 | element 3 |
| 6 | -2.0242 | 0.0575 | air |  |
| 7 | infinity | 0.0575 | air | stop |
| 8 | 1.6116 | 0.5696 | 1.51633 / 64.15 | element 4 |
| 9 | -1.0213 | 0.2301 | 1.80518 / 25.43 | element 5 |
| 10 | -2.1617 | 0.0575 | air |  |
| 11 | infinity | 0.2877 | 1.53172 / 48.9 |  |
| 12 | infinity | 0.3625 | air |  |
| 13 | -0.8009 | 0.2301 | 1.72825 / 28.46 | element 6 |
| 14 | -1.3705 | 0.3855 | air |  |
| 15 | infinity | 0.5754 | 1.51633 / 64.15 |  |
| 16 | infinity | -0.143599 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 50.463 deg | 0.9184 | mm | 0.0184 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives another value than this: `ih` (calculated 0.863293). The
  patent means something else, or the number was misread.
- The patent does not print the object distance. The image of an object at infinity falls inside the
  last glass plate. It would fall on the last surface, where the fiber bundle touches, for an object
  6.6 in front of surface 1.
