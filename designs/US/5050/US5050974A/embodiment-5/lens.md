# Endoscope objective, 7 elements, 1 mm, f/5.1

- lens: US5050974A/embodiment-5
- source: US5050974A
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.1
- half_field_deg: 56.79
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.1, with a half field
of 56.79 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.79 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2938 | 1.883 / 40.78 | element 1 |
| 2 | 0.5752 | 0.3779 | air |  |
| 3 | 3.6466 | 0.4113 | 1.76182 / 26.55 | element 2 |
| 4 | -0.6895 | 0.1763 | 1.60729 / 49.19 | element 3 |
| 5 | -1.7504 | 0.0588 | air |  |
| 6 | infinity | 0.0588 | air | stop |
| 7 | -4.2368 | 0.2644 | 1.72916 / 54.68 | element 4 |
| 8 | -1.217 | 0.0588 | air |  |
| 9 | infinity | 0.47 | 1.51633 / 64.15 |  |
| 10 | infinity | 0.4113 | 1.52 / 74 |  |
| 11 | infinity | 0.0588 | air |  |
| 12 | 10.21 | 0.2627 | 1.84666 / 23.78 | element 5 |
| 13 | 1.0151 | 0.8813 | 1.51633 / 64.15 | element 6 |
| 14 | -2.7301 | 0.2563 | air |  |
| 15 | 2.4108 | 0.47 | 1.883 / 40.78 | element 7 |
| 16 | infinity | 0.9988 | air |  |
| 17 | infinity | 0.235 | 1.51633 / 64.15 |  |
| 18 | infinity | -0.462124 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| ih | image height of the chief ray, magnitude | 56.79 deg | 0.9693 | mm | 0.0194 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
