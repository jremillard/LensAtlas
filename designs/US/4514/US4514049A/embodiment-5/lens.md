# Camera lens, 6 elements, 342 mm, f/11.2

- lens: US4514049A/embodiment-5
- source: US4514049A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 342
- f_number: 11.2
- half_field_deg: 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system for finite conjugate
distances". It has 6 elements with spherical surfaces only. The focal length is 342 mm at f/11.2,
with a half field of 17.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.764 | 18.821 | 1.65844 / 50.8 | element 1 |
| 2 | 124.102 | 9.556 | air |  |
| 3 | -154.438 | 4.227 | 1.61659 / 36.6 | element 2 |
| 4 | 168.128 | 5.19 | air |  |
| 5 | 3460 | 8.65 | 1.744 / 44.9 | element 3 |
| 6 | -116.975 | 6.055 | air |  |
| 7 | infinity | 6.055 | air | stop |
| 8 | 116.975 | 8.65 | 1.744 / 44.9 | element 4 |
| 9 | -3460 | 5.19 | air |  |
| 10 | -168.128 | 4.227 | 1.61659 / 36.6 | element 5 |
| 11 | 154.438 | 9.556 | air |  |
| 12 | -124.102 | 18.821 | 1.65844 / 50.8 | element 6 |
| 13 | -92.764 | 296.320612 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 342 | mm | 1.37 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
