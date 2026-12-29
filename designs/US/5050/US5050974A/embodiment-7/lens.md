# Endoscope objective, 6 elements, 1 mm, f/4.73

- lens: US5050974A/embodiment-7
- source: US5050974A
- example: Embodiment 7, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.73
- half_field_deg: 45.94
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/4.73, with a half
field of 45.94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.935 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2964 | 1.883 / 40.78 | element 1 |
| 2 | 0.5733 | 0.2359 | air |  |
| 3 | -8.1777 | 0.4149 | 1.76182 / 26.55 | element 2 |
| 4 | -1.0023 | 0.0593 | air |  |
| 5 | infinity | 0.6944 | air | stop |
| 6 | -3.3322 | 0.2559 | 1.72916 / 54.68 | element 3 |
| 7 | -1.0387 | 0.0593 | air |  |
| 8 | infinity | 0.2371 | 1.51633 / 64.15 |  |
| 9 | infinity | 0.0593 | air |  |
| 10 | infinity | 0.4149 | 1.52 / 74 |  |
| 11 | infinity | 0.0593 | air |  |
| 12 | 3.3312 | 0.8416 | 1.51633 / 64.15 | element 4 |
| 13 | -0.9211 | 0.2323 | 1.84666 / 23.78 | element 5 |
| 14 | -6.2157 | 0.2744 | air |  |
| 15 | 2.707 | 0.4742 | 1.883 / 40.78 | element 6 |
| 16 | infinity | 0.8892 | 1.54814 / 45.78 |  |
| 17 | infinity | 0.2371 | 1.51633 / 64.15 |  |
| 18 | infinity | -0.107742 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |
| ih | image height of the chief ray, magnitude | 45.935 deg | 0.9779 | mm | 0.0196 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.793739). The
  patent means something else, or the number was misread.
