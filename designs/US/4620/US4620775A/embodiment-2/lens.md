# Camera lens, 3 elements, 100 mm, f/8

- lens: US4620775A/embodiment-2
- source: US4620775A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 8
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Front-diaphragm wide angle lens". It has 3
elements with spherical surfaces only. The focal length is 100 mm at f/8, with a half field of 32.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 6.4 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.326 | 6.8 | 1.8045 / 39.6 | element 1 |
| 2 | -53.542 | 0.77 | air |  |
| 3 | -35.159 | 2.85 | 1.69895 / 30.1 | element 2 |
| 4 | 47.138 | 2.91 | air |  |
| 5 | -40.245 | 8.47 | 1.7725 / 49.6 | element 3 |
| 6 | -28.17 | 96.277182 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Field: the patent has no heading of its own for this table. The heading above Embodiment 1, with a
  full angle of 65 degrees, is taken for both.
