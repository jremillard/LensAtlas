# Camera lens, 5 elements, 10 mm, f/2.8

- lens: US4568151A/embodiment-1
- source: US4568151A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 5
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

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 5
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
| 1 | 3.0633 | 0.7537 | 1.83481 / 42.7 | element 1 |
| 2 | 7.2612 | 0.3624 | air |  |
| 3 | -12.7939 | 0.2899 | 1.78472 / 25.7 | element 2 |
| 4 | 2.3634 | 0.8117 | 1.5927 / 35.3 | element 3 |
| 5 | 9.6117 | 0.3104 | air |  |
| 6 | infinity | 0.1839 | air | stop |
| 7 | 5.7283 | 0.7247 | 1.62588 / 35.7 | element 4 |
| 8 | -5.9487 | 1.8223 | air |  |
| 9 | -2.3029 | 0.2899 | 1.7725 / 49.6 | element 5 |
| 10 | -4.3465 | 4.249237 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
