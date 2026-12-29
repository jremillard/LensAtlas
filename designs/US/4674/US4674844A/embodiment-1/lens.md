# Endoscope objective, 5 elements, 1 mm, f/3.78

- lens: US4674844A/embodiment-1
- source: US4674844A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.78
- half_field_deg: 57.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm at f/3.78, with
a half field of 57.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.252 | 1.51633 / 64.15 | element 1 |
| 2 | 0.6655 | 1.2601 | air |  |
| 3 | 2.2444 | 0.252 | 1.741 / 52.68 | element 2 |
| 4 | -6.8676 | 0.0504 | air |  |
| 5 | infinity | 0.0504 | air | stop |
| 6 | 2.5764 | 0.5544 | 1.62041 / 60.27 | element 3 |
| 7 | -0.504 | 0.2016 | 1.80518 / 25.43 | element 4 |
| 8 | -0.9738 | 0.7436 | air |  |
| 9 | -0.699 | 0.252 | 1.72825 / 28.46 | element 5 |
| 10 | -1.2601 | 0.668018 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 57.5 deg | 1.004 | mm | 0.0201 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.942616). The
  patent means something else, or the number was misread.
