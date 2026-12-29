# Endoscope objective, 6 elements, 1 mm, f/3.04

- lens: US4806001A/embodiment-11
- source: US4806001A
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.04
- half_field_deg: 70.04
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3.04, with a half field
of 70.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.041 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.4983 | 0.3436 | 1.883 / 40.78 | element 1 |
| 2 | 0.8851 | 1.3387 | air |  |
| 3 | 3.1007 | 0.4124 | 1.72342 / 37.95 | element 2 |
| 4 | -6.9867 | 0.2456 | air |  |
| 5 | 6.4144 | 0.2062 | 1.6968 / 55.52 | element 3 |
| 6 | 2.4882 | 0.2368 | air |  |
| 7 | infinity | 0.086 | air | stop |
| 8 | 3.4511 | 0.8753 | 1.6583 / 57.33 | element 4 |
| 9 | -2.8298 | 0.0932 | air |  |
| 10 | 2.213 | 0.7745 | 1.6968 / 55.52 | element 5 |
| 11 | -6.8452 | 0.4152 | air |  |
| 12 | -1.5863 | 0.3436 | 1.72825 / 28.46 | element 6 |
| 13 | -5.3578 | 0.8408 | air |  |
| 14 | infinity | 0.3436 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.105468 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 11 in text.md |
| ih | image height of the chief ray, magnitude | 70.041 deg | 1.0969 | mm | 0.0219 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives another value than this: `ih` (calculated 1.05386). The
  patent means something else, or the number was misread.
- The patent does not print the object distance. The image of an object at infinity falls inside the
  last glass plate. It would fall on the last surface, where the fiber bundle touches, for an object
  8.8 in front of surface 1.
