# Endoscope objective, 7 elements, 1 mm, f/3.03

- lens: US4806001A/embodiment-12
- source: US4806001A
- example: Embodiment 12, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.03
- half_field_deg: 66.36
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 7 elements with spherical surfaces only. The focal length is 1 mm at f/3.03, with a half field
of 66.36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.1635 | 0.369 | 1.883 / 40.78 | element 1 |
| 2 | 0.9388 | 0.6126 | air |  |
| 3 | 3.8306 | 0.2583 | 1.7725 / 49.66 | element 2 |
| 4 | 2.2149 | 0.9078 | air |  |
| 5 | 2.8179 | 0.5166 | 1.72825 / 28.46 | element 3 |
| 6 | -2.8179 | 0.059 | air |  |
| 7 | infinity | 0.3247 | air | stop |
| 8 | 4.9768 | 0.8119 | 1.58913 / 60.97 | element 4 |
| 9 | -0.8827 | 0.2952 | 1.80518 / 25.43 | element 5 |
| 10 | -2.0002 | 0.0738 | air |  |
| 11 | infinity | 0.369 | 1.53172 / 48.9 |  |
| 12 | infinity | 0.0738 | air |  |
| 13 | 3.0482 | 0.6274 | 1.6516 / 58.52 | element 6 |
| 14 | -5.5591 | 0.3026 | air |  |
| 15 | -1.5381 | 0.2214 | 1.84666 / 23.78 | element 7 |
| 16 | -11.0629 | 0.3247 | air |  |
| 17 | infinity | 0.7381 | 1.54869 / 45.55 |  |
| 18 | infinity | -0.088485 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 12 in text.md |
| ih | image height of the chief ray, magnitude | 66.36 deg | 1.1757 | mm | 0.0235 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives another value than this: `ih` (calculated 1.11924). The
  patent means something else, or the number was misread.
- The patent does not print the object distance. The image of an object at infinity falls inside the
  last glass plate. It would fall on the last surface, where the fiber bundle touches, for an object
  10.7 in front of surface 1.
