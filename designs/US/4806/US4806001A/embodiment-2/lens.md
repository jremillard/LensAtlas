# Endoscope objective, 6 elements, 1 mm, f/3.1

- lens: US4806001A/embodiment-2
- source: US4806001A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.1
- half_field_deg: 50.02
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.1, with a half field of
50.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.015 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.6033 | 0.2864 | 1.883 / 40.78 | element 1 |
| 2 | 0.7446 | 1.0439 | air |  |
| 3 | 1.9155 | 0.3136 | 1.741 / 52.68 | element 2 |
| 4 | 13.9967 | 0.3855 | air |  |
| 5 | -13.9967 | 0.3136 | 1.741 / 52.68 | element 3 |
| 6 | -1.9155 | 0.0573 | air |  |
| 7 | infinity | 0.0573 | air | stop |
| 8 | 1.3927 | 0.6192 | 1.51633 / 64.15 | element 4 |
| 9 | -0.9683 | 0.2291 | 1.80518 / 25.43 | element 5 |
| 10 | -1.9872 | 0.0573 | air |  |
| 11 | infinity | 0.2864 | 1.53172 / 48.9 |  |
| 12 | infinity | 0.3023 | air |  |
| 13 | -0.8271 | 0.2291 | 1.72825 / 28.46 | element 6 |
| 14 | -1.4614 | 0.5727 | air |  |
| 15 | infinity | 0.2864 | 1.51633 / 64.15 |  |
| 16 | infinity | -0.112335 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 50.015 deg | 0.9142 | mm | 0.0183 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives another value than this: `ih` (calculated 0.859812). The
  patent means something else, or the number was misread.
- The patent does not print the object distance. The image of an object at infinity falls inside the
  last glass plate. It would fall on the last surface, where the fiber bundle touches, for an object
  8.5 in front of surface 1.
