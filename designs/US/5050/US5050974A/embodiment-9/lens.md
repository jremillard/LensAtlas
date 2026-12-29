# Endoscope objective, 7 elements, 1 mm, f/4.56

- lens: US5050974A/embodiment-9
- source: US5050974A
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.56
- half_field_deg: 46.82
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/4.56, with a half
field of 46.82 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.82 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3083 | 1.883 / 40.78 | element 1 |
| 2 | 0.4949 | 0.2401 | air |  |
| 3 | -3.9191 | 0.4316 | 1.76182 / 26.55 | element 2 |
| 4 | -0.8797 | 0.0617 | air |  |
| 5 | infinity | 0.2279 | air | stop |
| 6 | 3.6532 | 0.1233 | 1.84666 / 23.78 | element 3 |
| 7 | 1.2519 | 0.5584 | 1.51633 / 64.15 | element 4 |
| 8 | -0.8993 | 0.0617 | air |  |
| 9 | infinity | 0.2466 | 1.51633 / 64.15 |  |
| 10 | infinity | 0.4316 | 1.52 / 74 |  |
| 11 | infinity | 0.1467 | air |  |
| 12 | 3.8777 | 0.2757 | 1.84666 / 23.78 | element 5 |
| 13 | 0.9114 | 0.9248 | 1.51633 / 64.15 | element 6 |
| 14 | -13.0363 | 0.2774 | air |  |
| 15 | 2.5448 | 0.4932 | 1.883 / 40.78 | element 7 |
| 16 | infinity | 0.9248 | 1.54814 / 45.78 |  |
| 17 | infinity | 0.2466 | 1.51633 / 64.15 |  |
| 18 | infinity | -0.10427 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| ih | image height of the chief ray, magnitude | 46.82 deg | 1.0171 | mm | 0.0203 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.823704). The
  patent means something else, or the number was misread.
