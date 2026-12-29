# Endoscope objective, 3 elements, 0.641 mm, f/5.18

- lens: US6256155B1/embodiment-9
- source: US6256155B1
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.641
- f_number: 5.18
- half_field_deg: 50
- magnification: -0.0575
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system". It
has 3 elements with spherical surfaces only. The focal length is 0.641 mm at f/5.18, with a half
field of 50 degrees. It is used at a magnification of -0.0575.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 1.3303 | 0.6927 | air |  |
| 3 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 4 | infinity | 0.03 | air |  |
| 5 | infinity | 4.039 | 1.883 / 40.76 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | infinity | 0.05 | air | stop |
| 8 | 2.1515 | 1.1537 | 1.883 / 40.76 | element 2 |
| 9 | infinity | 0.03 | air |  |
| 10 | infinity | 0.4 | 1.52287 / 59.89 |  |
| 11 | infinity | 0.03 | air |  |
| 12 | infinity | 0.4 | 1.514 / 75 |  |
| 13 | infinity | 0.03 | air |  |
| 14 | infinity | 0.6911 | 1.883 / 40.76 | element 3 |
| 15 | -2.1528 | 0.7187 | air |  |
| 16 | infinity | 0.6 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.05408517 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.641 | mm | 0.006 | printed | lens table of Embodiment 9 in text.md |
| ih | image height of the chief ray, magnitude | 50.0 deg | 0.5 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.
