# Camera lens, 4 elements, 4.57 mm, f/2.83

- lens: US7548385B2/embodiment-5-lens-table-6
- source: US7548385B2
- example: Embodiment 5 lens table 6, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- f_number: 2.83
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Hoya Corporation from the patent "Wide-angle lens system". It has 4 elements with
spherical surfaces only. The focal length is 4.57 mm at f/2.83, with a half field of 35.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.5 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.174 | 1.5 | 1.757 / 47.8 | element 1 |
| 2 | 2.959 | 6 | air |  |
| 3 | -10.544 | 2.5 | 1.804 / 46.6 | element 2 |
| 4 | -6.02 | 2.94 | air |  |
| 5 | 9.449 | 4.52 | 1.7725 / 49.6 | element 3 |
| 6 | -4.616 | 0.06 | air |  |
| 7 | -4.46 | 1 | 1.92286 / 18.9 | element 4 |
| 8 | -13.79 | 6.567746 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0183 | printed | lens table of Embodiment 5 lens table 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 6.57 | mm | 0.0263 | printed | lens table of Embodiment 5 lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
