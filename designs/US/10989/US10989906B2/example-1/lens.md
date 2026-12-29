# Microscope tube lens, 7 elements, 180 mm

- lens: US10989906B2/example-1
- source: US10989906B2
- example: Example 1
- type: microscope tube lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by OLYMPUS CORPORATION from the patent "Microscope imaging optical system and
light-field microscope including the microscope imaging optical system". It has 7 elements with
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
| 1 | 24.2804 | 3.0115 | 1.78472 / 25.68 | element 1 |
| 2 | 47.9341 | 13.2756 | air |  |
| 3 | 28.3335 | 1.0272 | 1.6398 / 34.47 | element 2 |
| 4 | 12.7677 | 3.1345 | air |  |
| 5 | 13.1581 | 6.4123 | 1.497 / 81.55 | element 3 |
| 6 | -20.3492 | 8.3922 | 1.78472 / 25.68 | element 4 |
| 7 | 61.2789 | 31.4873 | air |  |
| 8 | -12.121 | 3.4473 | 1.6398 / 34.47 | element 5 |
| 9 | -96.9333 | 13.7561 | air |  |
| 10 | -33.2466 | 4.4938 | 1.78472 / 25.68 | element 6 |
| 11 | -25.3688 | 0.6925 | air |  |
| 12 | 9634.5724 | 3.996 | 1.78472 / 25.68 | element 7 |
| 13 | -48.5903 | 46.15999 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | text, focal length of the imaging lens |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Only the imaging lens (surfaces 19 to 31 of the table) is used. The table goes on with a microlens
  array, which is many small lenses side by side.
- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Aperture: it follows from the numerical aperture of 0.75 and the magnification of 20 of the
  objective.
