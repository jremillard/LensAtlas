# Endoscope objective, 4 elements, 1.443 mm, f/5.6

- lens: US6905462B1/example-6
- source: US6905462B1
- example: Example 6, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.443
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Corporation from the patent "Endoscope image pickup optical
system". It has 4 elements with spherical surfaces only. The focal length is 1.443 mm at f/5.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 0.065 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.7692 / 71.9 |  |
| 2 | infinity | 0.1 | air |  |
| 3 | infinity | 0.57 | 1.51633 / 64.14 | element 1 |
| 4 | 0.855 | 0.13 | air |  |
| 5 | -5.076 | 0.99 | 1.497 / 81.54 | element 2 |
| 6 | -0.728 | 0.23 | air |  |
| 7 | 2.601 | 0.3 | 1.84666 / 23.78 | element 3 |
| 8 | 1.19 | 1.17 | 1.72916 / 54.68 | element 4 |
| 9 | infinity | 0.38 | air |  |
| 10 | infinity | 1.5 | 1.51633 / 64.14 |  |
| 11 | infinity | -0.121722 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.443 | mm | 0.006 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the text says that it is between the negative first lens and the next lens.
