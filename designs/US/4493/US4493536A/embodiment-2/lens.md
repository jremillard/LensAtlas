# Camera lens, 5 elements, 100 mm, f/2.8

- lens: US4493536A/embodiment-2
- source: US4493536A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted telephoto type lens
system". It has 5 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a
half field of 38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.04 | 5.89 | 1.6968 / 55.52 | element 1 |
| 2 | 59.26 | 55.55 | air |  |
| 3 | 139.34 | 17.28 | 1.811 / 44.86 | element 2 |
| 4 | -233.02 | 39.89 | air |  |
| 5 | -73.88 | 15.81 | 1.75 / 25.14 | element 3 |
| 6 | 265.81 | 2.8 | air |  |
| 7 | -252.01 | 7.51 | 1.7725 / 49.77 | element 4 |
| 8 | -73.9 | 0.3 | air |  |
| 9 | 724.23 | 7.86 | 1.7545 / 51.57 | element 5 |
| 10 | -114.9 | 127.748572 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 127.75 | mm | 0.511 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
