# Microscope tube lens, 6 elements, 180 mm

- lens: US10989906B2/example-2
- source: US10989906B2
- example: Example 2
- type: microscope tube lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by OLYMPUS CORPORATION from the patent "Microscope imaging optical system and
light-field microscope including the microscope imaging optical system". It has 6 elements with
spherical surfaces only. The focal length is 180 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 13.5.
- Field: image heights up to 11.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.0232 | 5.5 | 1.497 / 81.55 | element 1 |
| 2 | -64.8748 | 4.5 | air |  |
| 3 | -50.5176 | 2 | 1.801 / 34.97 | element 2 |
| 4 | infinity | 41.989 | air |  |
| 5 | 62.6438 | 3 | 1.80518 / 25.43 | element 3 |
| 6 | -77.4269 | 8.3202 | air |  |
| 7 | -26.963 | 2 | 1.801 / 34.97 | element 4 |
| 8 | 40.795 | 38.5908 | air |  |
| 9 | 88.3639 | 2.8 | 1.80518 / 25.43 | element 5 |
| 10 | 57.3177 | 4.3 | air |  |
| 11 | 121.5478 | 5 | 1.497 / 81.55 | element 6 |
| 12 | -35.0232 | 22.95706 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | text, focal length of the imaging lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Only the imaging lens (surfaces 29 to 40 of the table) is used. The table goes on with a microlens
  array, which is many small lenses side by side.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.75 and the magnification of 20 of the
  objective.
