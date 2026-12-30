# Laser scanning lens, 3 elements, 259.1 mm, f/5.4

- lens: US4828375A/table-1
- source: US4828375A
- example: Table 1, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 259.1
- f_number: 5.4
- half_field_deg: 5.5
- wavelength_um: 0.6328
- reading: program

## Description

A laser scanning lens by Industrial Technology Research Institute from the patent "Lens for scanning
devices". It has 3 elements with spherical surfaces only. The focal length is 259.1 mm at f/5.4,
with a half field of 5.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The refractive index is at 632.8 nm, the Abbe number at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 530.18 | 15.4 | 1.644 / 33.84 | element 1 |
| 2 | -133.89 | 5.32 | air |  |
| 3 | -124.382 | 7 | 1.756 / 26.53 | element 2 |
| 4 | -262.226 | 0 | air |  |
| 5 | 1150.25 | 15 | 1.515 / 64.17 | element 3 |
| 6 | -935.5 | 239.960515 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 259.1 | mm | 1.04 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Thickness: the patent prints every air space twice, in the rows of both surfaces beside it, and
  the glass thicknesses 7 and 15 on lines of their own.
- Aperture: the text prints a clear aperture of 48 mm. The F-number is the focal length divided by
  it.
- Index: the printed indices of SF12, SF14 and BK7 are those at 632.8 nm, the laser of the text.
- Field: the text says about 5.5 degrees to each side.
