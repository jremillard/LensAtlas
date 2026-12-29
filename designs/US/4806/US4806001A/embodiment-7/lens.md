# Endoscope objective, 6 elements, 1 mm, f/3

- lens: US4806001A/embodiment-7
- source: US4806001A
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 60.41
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3, with a half field of
60.41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.41 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3525 | 0.339 | 1.883 / 40.78 | element 1 |
| 2 | 0.7946 | 0.8793 | air |  |
| 3 | infinity | 0.339 | 1.53172 / 48.9 |  |
| 4 | infinity | 0.1627 | air |  |
| 5 | 2.5566 | 0.4746 | 1.72825 / 28.46 | element 2 |
| 6 | -2.5566 | 0.1182 | air |  |
| 7 | infinity | 0.2585 | air | stop |
| 8 | 4.6183 | 0.6183 | 1.58913 / 60.97 | element 3 |
| 9 | -0.8237 | 0.2712 | 1.80518 / 25.43 | element 4 |
| 10 | -1.6936 | 0.1794 | air |  |
| 11 | 2.4014 | 0.4746 | 1.6583 / 57.33 | element 5 |
| 12 | -32.2502 | 0.2936 | air |  |
| 13 | -1.2908 | 0.2373 | 1.80518 / 25.43 | element 6 |
| 14 | -7.7878 | 0.3276 | air |  |
| 15 | infinity | 0.678 | 1.54869 / 45.55 |  |
| 16 | infinity | -0.106652 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| ih | image height of the chief ray, magnitude | 60.41 deg | 1.082 | mm | 0.0216 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives another value than this: `ih` (calculated 1.03107). The
  patent means something else, or the number was misread.
- The patent does not print the object distance. The image of an object at infinity falls inside the
  last glass plate. It would fall on the last surface, where the fiber bundle touches, for an object
  9.0 in front of surface 1.
