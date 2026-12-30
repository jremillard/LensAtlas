# Camera lens, 8 elements, 100 mm, f/2.83

- lens: US4764000A/embodiment-9
- source: US4764000A
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 2.83
- half_field_deg: not given
- magnification: -0.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Telephoto lens system with three
relatively shiftable lens groups". It has 8 elements with spherical surfaces only. The focal length
is 100 mm at f/2.83.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 267.053 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -760.653 | 3.2 | 1.5168 / 64.2 | element 1 |
| 2 | -118.661 | 0.15 | air |  |
| 3 | 39.369 | 5 | 1.691 / 54.75 | element 2 |
| 4 | 145.979 | 0.15 | air |  |
| 5 | 26.674 | 5.51 | 1.691 / 54.75 | element 3 |
| 6 | 74.864 | 0.32 | air |  |
| 7 | 93.138 | 2.5 | 1.74 / 31.72 | element 4 |
| 8 | 20.313 | 5.4 | air |  |
| 9 | 180.278 | 2.5 | 1.6968 / 56.47 | element 5 |
| 10 | 52.453 | 7.9 | air |  |
| 11 | -25.304 | 3.5 | 1.834 / 37.05 | element 6 |
| 12 | -25.989 | 24 | air |  |
| 13 | -25.76 | 3.5 | 1.80741 / 31.59 | element 7 |
| 14 | -31.441 | 0.15 | air |  |
| 15 | 113.66 | 4 | 1.5168 / 64.2 | element 8 |
| 16 | -81.253 | 91.5529 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.5, like the distance of the image.
