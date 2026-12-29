# Endoscope objective, 8 elements, 1 mm, f/4.88

- lens: US5050974A/embodiment-10
- source: US5050974A
- example: Embodiment 10, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.88
- half_field_deg: 57.53
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/4.88, with a half
field of 57.53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.535 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2488 | 1.883 / 40.78 | element 1 |
| 2 | 0.7435 | 0.5417 | air |  |
| 3 | 1.3809 | 0.2764 | 1.84666 / 23.78 | element 2 |
| 4 | -1.3809 | 0.0276 | air |  |
| 5 | infinity | 0.0829 | air | stop |
| 6 | -0.8646 | 0.1382 | 1.84666 / 23.78 | element 3 |
| 7 | 0.8646 | 0.4809 | 1.51633 / 64.15 | element 4 |
| 8 | -0.8646 | 0.0553 | air |  |
| 9 | 47.8043 | 0.4146 | 1.6968 / 55.52 | element 5 |
| 10 | -1.2394 | 0.0553 | air |  |
| 11 | infinity | 0.8292 | 1.52 / 74 |  |
| 12 | infinity | 0.2266 | air |  |
| 13 | -1.5777 | 0.1658 | 1.84666 / 23.78 | element 6 |
| 14 | -5.2858 | 0.3206 | 1.51633 / 64.15 | element 7 |
| 15 | -2.7855 | 0.2545 | air |  |
| 16 | 2.3306 | 0.4699 | 1.7725 / 49.66 | element 8 |
| 17 | infinity | 0.8292 | 1.54814 / 45.78 |  |
| 18 | infinity | 0.2211 | 1.51633 / 64.15 |  |
| 19 | infinity | -0.123074 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |
| ih | image height of the chief ray, magnitude | 57.535 deg | 0.9121 | mm | 0.0182 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
