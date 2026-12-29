# Camera lens, 5 elements, 35 mm, f/2.9

- lens: US5546236A/embodiment-6
- source: US5546236A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 5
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
has 5 elements with spherical surfaces only. The focal length is 35 mm at f/2.9, with a half field
of 31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.734 | 3.5 | 1.7725 / 49.66 | element 1 |
| 2 | 29.837 | 1.9 | air |  |
| 3 | -54.519 | 1 | 1.68893 / 31.08 | element 2 |
| 4 | 11.521 | 0.8 | air |  |
| 5 | 24.25 | 3 | 1.804 / 46.57 | element 3 |
| 6 | -13.323 | 1 | 1.53172 / 48.9 | element 4 |
| 7 | -83.626 | 1 | air |  |
| 8 | infinity | 2 | air | stop |
| 9 | -10.887 | 2 | 1.51633 / 64.15 | element 5 |
| 10 | -10.898 | 24.56269 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 24.6 | mm | 0.0984 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
