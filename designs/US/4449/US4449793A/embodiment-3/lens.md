# Camera lens, 11 elements, 100 mm, f/2

- lens: US4449793A/embodiment-3
- source: US4449793A
- example: Embodiment 3, in text.md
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
| 1 | 222.44 | 15.32 | 1.5168 / 64.1 | element 1 |
| 2 | 840.03 | 0.41 | air |  |
| 3 | 122.05 | 9.96 | 1.6204 / 60.3 | element 2 |
| 4 | 54.12 | 23.91 | air |  |
| 5 | 126.19 | 8.16 | 1.6204 / 60.3 | element 3 |
| 6 | 55.48 | 16.74 | air |  |
| 7 | 337.53 | 47.12 | 1.7552 / 27.5 | element 4 |
| 8 | -348.17 | 10 | air |  |
| 9 | 319.61 | 7.85 | 1.8052 / 25.4 | element 5 |
| 10 | 540.45 | 7.5 | air |  |
| 11 | 255.83 | 19.33 | 1.805 / 41 | element 6 |
| 12 | -115.44 | 1.02 | air |  |
| 13 | -192.21 | 8.19 | 1.8052 / 25.4 | element 7 |
| 14 | 123.96 | 12 | air |  |
| 15 | -176.22 | 8.6 | 1.6968 / 55.5 | element 8 |
| 16 | -99.87 | 12.5 | air |  |
| 17 | -189.34 | 4.5 | 1.8052 / 25.4 | element 9 |
| 18 | -2018.37 | 14.5 | 1.7425 / 52.5 | element 10 |
| 19 | -123.63 | 0.4 | air |  |
| 20 | 483.41 | 14 | 1.6968 / 55.5 | element 11 |
| 21 | -292.75 | 151.235864 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- The spaces for close focusing: d10 from 7.5 to 4.115, d12 from 1.02 to 4.405, d16 from 12.5 to
  4.978. The object distance that belongs to them is not printed.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table names the aperture stop beside the space after surface 8. The middle of the space
  is taken.
