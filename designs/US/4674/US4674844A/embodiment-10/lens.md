# Endoscope objective, 6 elements, 1 mm, f/3

- lens: US4674844A/embodiment-10
- source: US4674844A
- example: Embodiment 10, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3, with a
half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.0027 | 0.3336 | 1.883 / 40.78 | element 1 |
| 2 | 0.8672 | 0.5337 | air |  |
| 3 | infinity | 0.3336 | 1.53172 / 48.9 |  |
| 4 | infinity | 0.2763 | air |  |
| 5 | 3.3266 | 0.3885 | 1.741 / 52.68 | element 2 |
| 6 | -5.1676 | 0.2001 | air |  |
| 7 | -1.3143 | 0.7465 | 1.741 / 52.68 | element 3 |
| 8 | -1.3763 | 0.0667 | air |  |
| 9 | infinity | 0.0667 | air | stop |
| 10 | 1.1237 | 0.9237 | 1.51633 / 64.15 | element 4 |
| 11 | -0.8226 | 0.2668 | 1.80518 / 25.43 | element 5 |
| 12 | -1.4219 | 0.4003 | air |  |
| 13 | -0.8672 | 0.3336 | 1.72825 / 28.46 | element 6 |
| 14 | -1.8779 | 0.6671 | air |  |
| 15 | infinity | 0.3336 | 1.51633 / 64.15 |  |
| 16 | infinity | -0.094458 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 10 in text.md |
| ih | image height of the chief ray, magnitude | 60.0 deg | 1.063 | mm | 0.0213 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 1.01659). The
  patent means something else, or the number was misread.
