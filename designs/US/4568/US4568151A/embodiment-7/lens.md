# Camera lens, 6 elements, 10 mm, f/2.8

- lens: US4568151A/embodiment-7
- source: US4568151A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.8
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 6
elements with spherical surfaces only. The focal length is 10 mm at f/2.8, with a half field of 31.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0426 | 0.8187 | 1.7725 / 49.7 | element 1 |
| 2 | 7.1238 | 0.2632 | air |  |
| 3 | -26.4685 | 0.2924 | 1.72825 / 28.5 | element 2 |
| 4 | 3.9081 | 0.731 | 1.48749 / 70.2 | element 3 |
| 5 | 27.2801 | 0.3801 | air |  |
| 6 | infinity | 0.2865 | air | stop |
| 7 | 28.2087 | 0.2632 | 1.47069 / 67.4 | element 4 |
| 8 | 2.7853 | 0.9211 | 1.6393 / 44.9 | element 5 |
| 9 | -9.8326 | 1.227 | air |  |
| 10 | -2.0517 | 0.2924 | 1.883 / 40.8 | element 6 |
| 11 | -3.2353 | 4.407557 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
