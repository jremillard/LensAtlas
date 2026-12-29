# Camera lens, 8 elements, 100 mm, f/2.8

- lens: US4449793A/embodiment-7
- source: US4449793A
- example: Embodiment 7, in text.md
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
| 1 | 431.34 | 12.02 | 1.6968 / 56.5 | element 1 |
| 2 | 1865.48 | 0.49 | air |  |
| 3 | 103.89 | 4.51 | 1.4875 / 70.1 | element 2 |
| 4 | 48.92 | 20.03 | air |  |
| 5 | 147.38 | 4.51 | 1.5038 / 66.8 | element 3 |
| 6 | 48.28 | 30.05 | air |  |
| 7 | 158.12 | 39.26 | 1.7495 / 35.2 | element 4 |
| 8 | -309.2 | 17.78 | air |  |
| 9 | 557.59 | 9.41 | 1.7425 / 52.5 | element 5 |
| 10 | -109.17 | 1.996 | air |  |
| 11 | -156.56 | 9.52 | 1.8052 / 25.4 | element 6 |
| 12 | 131.46 | 10.004 | air |  |
| 13 | -222.17 | 8.01 | 1.6 / 64.4 | element 7 |
| 14 | -77 | 12.99 | air |  |
| 15 | 622.16 | 9.9 | 1.6031 / 60.7 | element 8 |
| 16 | -155.61 | 149.318709 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- The spaces for close focusing: d10 from 1.996 to 5.99, d12 from 10.004 to 6.01, d14 from 12.99 to
  5.01. The object distance that belongs to them is not printed.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the table names the aperture stop beside the space after surface 8. The middle of the space
  is taken.
