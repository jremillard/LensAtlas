# Camera lens, 3 elements, 1000.09 mm, f/10

- lens: US6226132B1/embodiment-1-lens-table-2
- source: US6226132B1
- example: Embodiment 1 lens table 2, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1000.09
- f_number: 10
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Achromatic lens system". It
has 3 elements with spherical surfaces only. The focal length is 1000.09 mm at f/10.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 385.528 | 9.5 | 1.48749 / 70.2 | element 1 |
| 2 | 210.646 | 12.5 | 1.43875 / 95 | element 2 |
| 3 | -605.256 | 10 | 1.734 / 51.5 | element 3 |
| 4 | -1618.062 | 979.819235 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1000.09 | mm | 4 | printed | lens table of Embodiment 1 lens table 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 979.82 | mm | 3.92 | printed | lens table of Embodiment 1 lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
