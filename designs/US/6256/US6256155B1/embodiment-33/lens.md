# Endoscope objective, 3 elements, 1.255 mm, f/6.29

- lens: US6256155B1/embodiment-33
- source: US6256155B1
- example: Embodiment 33, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.255
- f_number: 6.29
- half_field_deg: 50.2
- magnification: -0.1138
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system". It
has 3 elements with spherical surfaces only. The focal length is 1.255 mm at f/6.29, with a half
field of 50.2 degrees. It is used at a magnification of -0.1138.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.2 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.883 / 40.76 | element 1 |
| 2 | 1.4055 | 0.9106 | air |  |
| 3 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 4 | infinity | 0.04 | air |  |
| 5 | infinity | 3.3313 | 1.883 / 40.76 |  |
| 6 | infinity | 0.1 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | infinity | 1.0527 | 1.883 / 40.76 | element 2 |
| 9 | -2.5247 | 0.9208 | air |  |
| 10 | infinity | 0.62 | 1.514 / 75 |  |
| 11 | infinity | 0.3 | air |  |
| 12 | 5.5668 | 0.9115 | 1.51633 / 64.14 | element 3 |
| 13 | infinity | 1.687 | air |  |
| 14 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.7 | 1.53172 / 48.91 |  |
| 16 | infinity | 0.06263593 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.255 | mm | 0.006 | printed | lens table of Embodiment 33 in text.md |
| ih | image height of the chief ray, magnitude | 50.2 deg | 1 | mm | 0.051 | printed | lens table of Embodiment 33 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.
