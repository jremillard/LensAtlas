# Endoscope objective, 7 elements, 1 mm, f/5

- lens: US5050974A/embodiment-11
- source: US5050974A
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5
- half_field_deg: 42.56
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5, with a half field
of 42.56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.56 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2595 | 1.883 / 40.78 | element 1 |
| 2 | 0.5514 | 0.3444 | air |  |
| 3 | 3.168 | 0.2595 | 1.84666 / 23.78 | element 2 |
| 4 | -3.7801 | 0.1038 | air |  |
| 5 | infinity | 0.1557 | air | stop |
| 6 | 2.8022 | 0.1038 | 1.84666 / 23.78 | element 3 |
| 7 | 1.1582 | 0.4152 | 1.51633 / 64.15 | element 4 |
| 8 | -0.9899 | 0.0519 | air |  |
| 9 | infinity | 0.3633 | 1.51633 / 64.15 |  |
| 10 | infinity | 0.0519 | air |  |
| 11 | 2.999 | 0.2595 | 1.6583 / 57.33 | element 5 |
| 12 | -1.448 | 0.0519 | air |  |
| 13 | infinity | 0.2076 | 1.51633 / 64.15 |  |
| 14 | infinity | 0.2617 | air |  |
| 15 | -0.8532 | 0.2076 | 1.84666 / 23.78 | element 6 |
| 16 | -19.2311 | 0.3281 | air |  |
| 17 | 2.6607 | 0.4152 | 1.7725 / 49.66 | element 7 |
| 18 | -3.2189 | 0.2076 | air |  |
| 19 | infinity | 0.7784 | 1.54814 / 45.78 |  |
| 20 | infinity | 0.2076 | 1.51633 |  |
| 21 | infinity | -0.124705 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 11 in text.md |
| ih | image height of the chief ray, magnitude | 42.56 deg | 0.8561 | mm | 0.0171 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.687558). The
  patent means something else, or the number was misread.
