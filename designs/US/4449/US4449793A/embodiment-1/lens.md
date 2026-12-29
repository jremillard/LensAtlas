# Camera lens, 11 elements, 100 mm, f/2

- lens: US4449793A/embodiment-1
- source: US4449793A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type wide angle
lens system". It has 11 elements with spherical surfaces only. The focal length is 100 mm at f/2,
with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 5 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.54 | 16 | 1.5168 / 64.1 | element 1 |
| 2 | 871.54 | 0.41 | air |  |
| 3 | 122 | 9.83 | 1.6204 / 60.3 | element 2 |
| 4 | 54.4 | 24 | air |  |
| 5 | 125.98 | 8.57 | 1.6204 / 60.3 | element 3 |
| 6 | 55.51 | 16.88 | air |  |
| 7 | 327.89 | 49.12 | 1.7618 / 26.6 | element 4 |
| 8 | -355.46 | 10 | air |  |
| 9 | 597.62 | 9.22 | 1.8052 / 25.4 | element 5 |
| 10 | 1232.92 | 8 | air |  |
| 11 | 274.02 | 20.15 | 1.805 / 41 | element 6 |
| 12 | -113.99 | 1.02 | air |  |
| 13 | -190.47 | 7.72 | 1.8052 / 25.4 | element 7 |
| 14 | 130.2 | 12 | air |  |
| 15 | -173.74 | 8.6 | 1.6968 / 55.5 | element 8 |
| 16 | -106.87 | 0.41 | air |  |
| 17 | -190.96 | 5 | 1.8052 / 25.4 | element 9 |
| 18 | -2780.97 | 14.5 | 1.7425 / 52.5 | element 10 |
| 19 | -126.31 | 12 | air |  |
| 20 | 487.45 | 17.5 | 1.6968 / 55.5 | element 11 |
| 21 | -234.07 | 151.084942 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- The spaces for close focusing: d10 from 8 to 5.754, d12 from 1.02 to 5.266, d19 from 12 to 4.279.
  The object distance that belongs to them is not printed.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table names the aperture stop beside the space after surface 8. The middle of the space
  is taken.
