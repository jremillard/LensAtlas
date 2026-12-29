# Endoscope objective, 6 elements, 1 mm, f/3.11

- lens: US4806001A/embodiment-9
- source: US4806001A
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.11
- half_field_deg: 69.14
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.11, with a half field
of 69.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69.135 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.7266 | 0.3579 | 1.883 / 40.78 | element 1 |
| 2 | 0.8615 | 1.6801 | air |  |
| 3 | 1.7123 | 0.8102 | 1.713 / 53.84 | element 2 |
| 4 | -3.5156 | 0.0039 | air |  |
| 5 | infinity | 0.0659 | air | stop |
| 6 | 2.4711 | 0.6563 | 1.51633 / 64.15 | element 3 |
| 7 | -0.7133 | 0.2863 | 1.80518 / 25.43 | element 4 |
| 8 | -1.2246 | 0.0636 | air |  |
| 9 | infinity | 0.1034 | 1.53172 / 48.9 |  |
| 10 | infinity | 0.172 | air |  |
| 11 | -0.962 | 0.2147 | 1.72825 / 28.46 | element 5 |
| 12 | -2.5078 | 0.0517 | air |  |
| 13 | 7.1019 | 0.5011 | 1.51633 / 64.15 | element 6 |
| 14 | -19.3899 | 0.7158 | air |  |
| 15 | infinity | 0.3579 | 1.51633 / 64.15 |  |
| 16 | infinity | -0.10974 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| ih | image height of the chief ray, magnitude | 69.135 deg | 1.1424 | mm | 0.0228 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives another value than this: `ih` (calculated 1.09524). The
  patent means something else, or the number was misread.
- The patent does not print the object distance. The image of an object at infinity falls inside the
  last glass plate. It would fall on the last surface, where the fiber bundle touches, for an object
  8.5 in front of surface 1.
