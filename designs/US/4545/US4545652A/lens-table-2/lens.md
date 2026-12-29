# Camera lens, 4 elements, 1 mm, f/6.3

- lens: US4545652A/lens-table-2
- source: US4545652A
- example: Lens table 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "Flat field lenses". It has 4 elements with spherical surfaces only.
The focal length is 1 mm at f/6.3.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1707 | 0.0674 | 1.6229 / 60.1 | element 1 |
| 2 | 0.2511 | 0.0003 | air |  |
| 3 | 0.138 | 0.0076 | 1.7231 / 29.3 | element 2 |
| 4 | 0.1115 | 0.0985 | air |  |
| 5 | infinity | 0.0985 | air | stop |
| 6 | -0.1115 | 0.0076 | 1.7231 / 29.3 | element 3 |
| 7 | -0.138 | 0.0003 | air |  |
| 8 | -0.2511 | 0.0674 | 1.6229 / 60.1 | element 4 |
| 9 | -0.1707 | 0.787752 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Lens table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.786 | mm | 0.006 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
