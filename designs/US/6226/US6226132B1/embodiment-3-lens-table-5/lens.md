# Camera lens, 3 elements, 999.98 mm, f/10

- lens: US6226132B1/embodiment-3-lens-table-5
- source: US6226132B1
- example: Embodiment 3 lens table 5, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 999.98
- f_number: 10
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Achromatic lens system". It
has 3 elements with spherical surfaces only. The focal length is 999.98 mm at f/10.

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
| 1 | 400.596 | 10 | 1.55963 / 61.2 | element 1 |
| 2 | 224.053 | 0.2 | air |  |
| 3 | 222.068 | 12.5 | 1.43875 / 95 | element 2 |
| 4 | -504.989 | 0.2 | air |  |
| 5 | -515.92 | 10 | 1.55963 / 61.2 | element 3 |
| 6 | -1650.708 | 978.976191 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 999.98 | mm | 4 | printed | lens table of Embodiment 3 lens table 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 978.96 | mm | 3.92 | printed | lens table of Embodiment 3 lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
