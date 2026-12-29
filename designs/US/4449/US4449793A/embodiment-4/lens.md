# Camera lens, 11 elements, 100 mm, f/2

- lens: US4449793A/embodiment-4
- source: US4449793A
- example: Embodiment 4, in text.md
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
- Stop: 4 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.63 | 15.5 | 1.5182 / 59 | element 1 |
| 2 | 782.58 | 0.41 | air |  |
| 3 | 102.1 | 9.96 | 1.618 / 63.4 | element 2 |
| 4 | 54.75 | 25.27 | air |  |
| 5 | 103.88 | 10.13 | 1.618 / 63.4 | element 3 |
| 6 | 56.27 | 18.61 | air |  |
| 7 | -512 | 49.07 | 1.8052 / 25.4 | element 4 |
| 8 | -242.66 | 8 | air |  |
| 9 | 213.26 | 13.39 | 1.8052 / 25.4 | element 5 |
| 10 | 12908.22 | 10 | air |  |
| 11 | -11793.84 | 23.43 | 1.7725 / 49.8 | element 6 |
| 12 | -121.53 | 1.02 | air |  |
| 13 | -172.62 | 9.52 | 1.8052 / 25.4 | element 7 |
| 14 | 160.26 | 9.5 | air |  |
| 15 | -206.98 | 4.5 | 1.8052 / 25.4 | element 8 |
| 16 | 1369.49 | 12.5 | 1.7425 / 52.5 | element 9 |
| 17 | -120.26 | 10 | air |  |
| 18 | -375.5 | 12.5 | 1.6968 / 55.5 | element 10 |
| 19 | -159.81 | 0.6 | air |  |
| 20 | 891.3 | 17 | 1.6968 / 55.5 | element 11 |
| 21 | -197.77 | 150.945411 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- The spaces for close focusing: d10 from 10 to 3.615, d12 from 1.02 to 7.405, d17 from 10 to 3.615.
  The object distance that belongs to them is not printed.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table names the aperture stop beside the space after surface 8. The middle of the space
  is taken.
