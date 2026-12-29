# Endoscope objective, 6 elements, 1 mm, f/5.47

- lens: US5050974A/embodiment-13
- source: US5050974A
- example: Embodiment 13, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.47
- half_field_deg: 28.51
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/5.47, with a half
field of 28.51 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.51 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2511 | 1.883 / 40.78 | element 1 |
| 2 | 1.0415 | 0.3516 | air |  |
| 3 | infinity | 2.5213 | 1.8061 / 40.95 |  |
| 4 | infinity | 0.1005 | air | stop |
| 5 | 3.2269 | 0.2511 | 1.51454 / 54.69 | element 2 |
| 6 | -1.9257 | 0.0506 | air |  |
| 7 | 2.8064 | 0.3415 | 1.51633 / 64.15 | element 3 |
| 8 | -2.7808 | 0.1005 | air |  |
| 9 | infinity | 0.7534 | 1.51633 / 64.15 |  |
| 10 | infinity | 0.2562 | air |  |
| 11 | -3.4521 | 0.2511 | 1.84666 / 23.78 | element 4 |
| 12 | 1.0907 | 0.6529 | 1.51633 / 64.15 | element 5 |
| 13 | -2.0553 | 0.3813 | air |  |
| 14 | 1.6451 | 0.5676 | 1.51633 / 64.15 | element 6 |
| 15 | infinity | 0.7534 | 1.54869 / 45.55 |  |
| 16 | infinity | 0.2009 | 1.51633 / 64.15 |  |
| 17 | infinity | -0.161077 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 13 in text.md |
| ih | image height of the chief ray, magnitude | 28.51 deg | 0.8287 | mm | 0.0166 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.493412). The
  patent means something else, or the number was misread.
