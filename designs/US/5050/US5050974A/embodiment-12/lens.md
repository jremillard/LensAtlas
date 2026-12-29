# Endoscope objective, 7 elements, 1 mm, f/5.62

- lens: US5050974A/embodiment-12
- source: US5050974A
- example: Embodiment 12, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.62
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.62, with a half
field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2405 | 1.883 / 40.78 | element 1 |
| 2 | 0.9296 | 0.3367 | air |  |
| 3 | infinity | 2.4146 | 1.8061 / 40.95 |  |
| 4 | infinity | 0.0962 | air | stop |
| 5 | 2.3932 | 0.4666 | 1.78472 / 25.71 | element 2 |
| 6 | -3.2917 | 0.0481 | air |  |
| 7 | 2.3396 | 0.6494 | 1.51633 / 64.15 | element 3 |
| 8 | -0.832 | 0.2405 | 1.84666 / 23.78 | element 4 |
| 9 | -14.5825 | 0.0962 | air |  |
| 10 | infinity | 0.3752 | 1.51633 / 64.15 | element 5 |
| 11 | -1.4667 | 0.0962 | air |  |
| 12 | infinity | 0.7215 | 1.51633 / 64.15 |  |
| 13 | infinity | 0.2453 | air |  |
| 14 | -1.0861 | 0.3848 | 1.883 / 40.78 | element 6 |
| 15 | -1.9685 | 0.1717 | air |  |
| 16 | 1.6004 | 0.5435 | 1.51633 / 64.15 | element 7 |
| 17 | infinity | 0.8995 | 1.54869 / 45.55 |  |
| 18 | infinity | 0.1924 | 1.51633 / 64.15 |  |
| 19 | infinity | -0.168201 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 12 in text.md |
| ih | image height of the chief ray, magnitude | 50.0 deg | 0.7937 | mm | 0.0159 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
