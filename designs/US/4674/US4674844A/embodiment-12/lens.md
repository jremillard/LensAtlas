# Endoscope objective, 6 elements, 1 mm, f/3

- lens: US4674844A/embodiment-12
- source: US4674844A
- example: Embodiment 12, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endscope". It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/3, with a
half field of 50 degrees.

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
| 1 | infinity | 0.2678 | 1.883 / 40.78 | element 1 |
| 2 | 0.9363 | 0.3749 | air |  |
| 3 | infinity | 2.6888 | 1.8061 / 40.95 |  |
| 4 | infinity | 0.1071 | air | stop |
| 5 | 2.3091 | 0.5196 | 1.64769 / 33.8 | element 2 |
| 6 | -2.3091 | 0.0536 | air |  |
| 7 | 2.5522 | 0.7231 | 1.51633 / 64.15 | element 3 |
| 8 | -1.0198 | 0.2678 | 1.84666 / 23.78 | element 4 |
| 9 | -5.4772 | 0.4713 | air |  |
| 10 | infinity | 0.4178 | 1.51633 / 64.15 | element 5 |
| 11 | -1.5629 | 0.0536 | air |  |
| 12 | infinity | 0.2678 | 1.53172 / 48.9 |  |
| 13 | infinity | 0.2892 | air |  |
| 14 | -1.0311 | 0.2678 | 1.883 / 40.78 | element 6 |
| 15 | -1.8843 | 0.5142 | air |  |
| 16 | infinity | 0.5356 | 1.51633 / 64.15 |  |
| 17 | infinity | -0.114653 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 12 in text.md |
| ih | image height of the chief ray, magnitude | 50.0 deg | 0.855 | mm | 0.0171 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.823036). The
  patent means something else, or the number was misread.
