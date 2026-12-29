# Endoscope objective, 4 elements, 1.465 mm, f/3.5

- lens: US4042295A/embodiment-1
- source: US4042295A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 1.465
- f_number: 3.5
- half_field_deg: 44.33
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Inc. from the patent "Retrofocus-type objective for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1.465 mm at f/3.5,
with a half field of 44.33 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 4.13 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | d2 | d7 |
|---|---|---|---|---|---|---|
| 1 | 1.465 | 3.5 | 44.33335 | infinity | 5.36 | 3.127941 |
| 2 | not given | 3.5 | not given | 15 | 5.157 | 3.304565 |
| 3 | not given | 3.5 | not given | 5 | 4.859 | 3.60078 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | 1.51633 / 64.1 | element 1 |
| 2 | 1.685 | d2 | air |  |
| 3 | -7.54 | 1 | 1.6968 / 55.7 | element 2 |
| 4 | -3.2 | 0.2 | air |  |
| 5 | 3.127 | 1.6 | 1.62041 / 60.3 | element 3 |
| 6 | -2.483 | 0.55 | 1.84666 / 23.9 | element 4 |
| 7 | -8.619 | d7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.465 | mm | 0.00586 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- fB = 2.961, which does not follow from the table, and the distances to the image 3.1, 3.3 and 3.6,
  which are rounded.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent prints its distance from surface 3, 1.23, 1.027 and 0.729 mm. The rear group
  moves for focusing, the stop stays 4.13 mm behind surface 2.
