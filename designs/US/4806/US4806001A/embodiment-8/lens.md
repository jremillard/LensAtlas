# Endoscope objective, 6 elements, 1 mm, f/3.01

- lens: US4806001A/embodiment-8
- source: US4806001A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.01
- half_field_deg: 70.02
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.01, with a half field
of 70.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.015 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.7307 | 0.3582 | 1.883 / 40.78 | element 1 |
| 2 | 0.9213 | 1.514 | air |  |
| 3 | 3.4686 | 0.451 | 1.72342 / 37.95 | element 2 |
| 4 | -2.7135 | 0.4225 | air |  |
| 5 | infinity | 0.0335 | air | stop |
| 6 | -1.9941 | 0.2149 | 1.64769 / 33.8 | element 3 |
| 7 | 10.3571 | 0.5806 | 1.7859 / 44.18 | element 4 |
| 8 | -2.3442 | 0.0116 | air |  |
| 9 | 2.4393 | 0.7777 | 1.6968 / 55.52 | element 5 |
| 10 | -4.4832 | 0.4755 | air |  |
| 11 | -1.1857 | 0.3582 | 1.72825 / 28.46 | element 6 |
| 12 | -1.8661 | 0.9316 | air |  |
| 13 | infinity | 0.3582 | 1.51633 / 64.15 |  |
| 14 | infinity | -0.098504 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| ih | image height of the chief ray, magnitude | 70.015 deg | 1.1433 | mm | 0.0229 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives another value than this: `ih` (calculated 1.10642). The
  patent means something else, or the number was misread.
- The patent does not print the object distance. The image of an object at infinity falls inside the
  last glass plate. It would fall on the last surface, where the fiber bundle touches, for an object
  9.4 in front of surface 1.
