# Endoscope objective, 3 elements, 0.661 mm, f/4.11

- lens: US6256155B1/embodiment-25
- source: US6256155B1
- example: Embodiment 25, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.661
- f_number: 4.11
- half_field_deg: 50
- magnification: -0.0599
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system". It
has 3 elements with spherical surfaces only. The focal length is 0.661 mm at f/4.11, with a half
field of 50 degrees. It is used at a magnification of -0.0599.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 1.2489 | 0.5958 | air |  |
| 3 | infinity | 4.039 | 1.883 / 40.76 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | infinity | 0.05 | air | stop |
| 6 | 1.7203 | 0.4897 | 1.883 / 40.76 | element 2 |
| 7 | 7.4565 | 0.1 | air |  |
| 8 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 9 | infinity | 0.03 | air |  |
| 10 | infinity | 0.4 | 1.514 / 75 |  |
| 11 | infinity | 0.03 | air |  |
| 12 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 13 | infinity | 0.252 | air |  |
| 14 | 1.6711 | 0.4317 | 1.883 / 40.76 | element 3 |
| 15 | 7.6612 | 0.5947 | air |  |
| 16 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.05788776 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.661 | mm | 0.006 | printed | lens table of Embodiment 25 in text.md |
| ih | image height of the chief ray, magnitude | 50.0 deg | 0.5 | mm | 0.051 | printed | lens table of Embodiment 25 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.
