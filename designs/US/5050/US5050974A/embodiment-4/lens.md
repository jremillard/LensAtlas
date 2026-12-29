# Endoscope objective, 6 elements, 1 mm, f/4.98

- lens: US5050974A/embodiment-4
- source: US5050974A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.98
- half_field_deg: 56.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 6 elements with spherical surfaces only. The focal length is 1 mm at f/4.98, with a half
field of 56.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2801 | 1.883 / 40.78 | element 1 |
| 2 | 0.612 | 0.3221 | air |  |
| 3 | 22.2335 | 0.3269 | 1.76182 / 26.55 | element 2 |
| 4 | -1.1753 | 0.1947 | air |  |
| 5 | infinity | 0.288 | air | stop |
| 6 | -2.6427 | 0.2739 | 1.72916 / 54.68 | element 3 |
| 7 | -1.0365 | 0.0884 | air |  |
| 8 | infinity | 0.8403 | 1.52 / 74 |  |
| 9 | infinity | 0.112 | air |  |
| 10 | 2.7229 | 0.7899 | 1.51633 / 64.15 | element 4 |
| 11 | -0.9884 | 0.2196 | 1.84666 / 23.78 | element 5 |
| 12 | -4.9509 | 0.2522 | air |  |
| 13 | 2.4923 | 0.4482 | 1.883 / 40.78 | element 6 |
| 14 | infinity | 0.8403 | 1.54814 / 45.78 |  |
| 15 | infinity | 0.2241 | 1.51633 / 64.15 |  |
| 16 | infinity | -0.11356 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | 56.5 deg | 0.9242 | mm | 0.0185 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
