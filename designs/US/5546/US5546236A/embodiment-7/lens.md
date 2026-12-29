# Camera lens, 4 elements, 35 mm, f/2.9

- lens: US5546236A/embodiment-7
- source: US5546236A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2.9
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle photographic lens system". It
has 4 elements with spherical surfaces only. The focal length is 35 mm at f/2.9, with a half field
of 31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.695 | 3.5 | 1.7725 / 49.66 | element 1 |
| 2 | 39.944 | 3.7 | air |  |
| 3 | -28.112 | 0.8 | 1.72825 / 28.46 | element 2 |
| 4 | 15.392 | 1 | air |  |
| 5 | 33.281 | 2.7 | 1.83481 / 42.72 | element 3 |
| 6 | -19.509 | 1 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | -9.929 | 2 | 1.72916 / 54.68 | element 4 |
| 9 | -10.496 | 26.882148 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Embodiment 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 26.9 | mm | 0.108 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
