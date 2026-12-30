# Camera lens, 8 elements, 1 mm, f/2.8

- lens: US4025170A/embodiment-2
- source: US4025170A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 37
- magnification: -0.134
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retro-focus type wide angle objective
lens". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/2.8, with a
half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 7.1407 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.23155 | 0.06316 | 1.61117 / 55.9 | element 1 |
| 2 | 0.70388 | 0.28121 | air |  |
| 3 | 1.50662 | 0.05263 | 1.61117 / 55.9 | element 2 |
| 4 | 0.9238 | 0.20631 | air |  |
| 5 | 2.98847 | 0.05263 | 1.60729 / 49.3 | element 3 |
| 6 | 0.8191 | 0.19952 | air |  |
| 7 | 1.65922 | 0.10526 | 1.72342 / 38 | element 4 |
| 8 | -10.16219 | 0.12219 | air |  |
| 9 | 1.08565 | 0.38597 | 1.60311 / 60.7 | element 5 |
| 10 | -1.46681 | 0.29961 | air |  |
| 11 | -0.63435 | 0.03509 | 1.74077 / 27.8 | element 6 |
| 12 | 2.01901 | 0.04912 | air |  |
| 13 | -2.67331 | 0.09474 | 1.6935 / 53.3 | element 7 |
| 14 | -0.59919 | 0.00702 | air |  |
| 15 | 85.43513 | 0.09123 | 1.6935 / 53.3 | element 8 |
| 16 | -1.33708 | 1.4422 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.3133 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.134, like the distance of the
  image.
- Misprint corrected: the thickness of surface 8 is printed as 1.12219 and taken as 0.12219. This
  gives the printed length of the lens (2.0457). The focal length is then 0.995 and the back focus
  1.310, close to the printed 1 and 1.3133.
- **Corrected:** the calculated image distance was 1.309594 here. The narrow beam on the axis meets at 1.4422;
  two separate calculations agree on this.
