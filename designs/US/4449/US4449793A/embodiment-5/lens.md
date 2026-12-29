# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4449793A/embodiment-5
- source: US4449793A
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type wide angle
lens system". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.8,
with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 8.89 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 398.86 | 12.02 | 1.6935 / 53.4 | element 1 |
| 2 | 1750.85 | 0.49 | air |  |
| 3 | 100.36 | 4.51 | 1.4875 / 70.1 | element 2 |
| 4 | 47.43 | 20.03 | air |  |
| 5 | 139.81 | 4.51 | 1.5038 / 66.8 | element 3 |
| 6 | 47.9 | 30.05 | air |  |
| 7 | 173.69 | 39.26 | 1.762 / 40.4 | element 4 |
| 8 | -481.58 | 17.78 | air |  |
| 9 | 785.15 | 9.41 | 1.7425 / 52.5 | element 5 |
| 10 | -114.85 | 5.5 | air |  |
| 11 | -308.31 | 9.52 | 1.8052 / 25.4 | element 6 |
| 12 | 127.72 | 6.5 | air |  |
| 13 | -217.14 | 8.01 | 1.6 / 64.4 | element 7 |
| 14 | -86.31 | 13 | air |  |
| 15 | 1003.75 | 9.9 | 1.6 / 64.4 | element 8 |
| 16 | -129.4 | 149.098541 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- The spaces for close focusing: d8 from 17.78 to 16.868, d14 from 13 to 3.418. The object distance
  that belongs to them is not printed.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table names the aperture stop beside the space after surface 8. The middle of the space
  is taken.
