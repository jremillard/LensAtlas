# Camera lens, 5 elements, 26 mm, f/2

- lens: US3944339A/example-1
- source: US3944339A
- example: Example 1, Table 1 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 2
- half_field_deg: 22.35
- wavelength_um: 0.5876
- reading: AI

## Description

A fast camera lens by Canon for a shutter and diaphragm in front of the lens instead of inside it,
for small movie or pocket cameras. It has five elements. The focal length is 26 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.445 | 3 | 1.7725 / 49.6 | element 1 |
| 2 | -44.635 | 1.85 | 1.64769 / 33.8 | element 2 |
| 3 | 45.846 | 4.23 | air |  |
| 4 | -15.233 | 1.63 | 1.68893 / 31.1 | element 3 |
| 5 | 21.407 | 1.2 | air |  |
| 6 | -33.113 | 2.73 | 1.7725 / 49.6 | element 4 |
| 7 | -12.198 | 0.15 | air |  |
| 8 | 20.022 | 2.1 | 1.7725 / 49.6 | element 5 |
| 9 | 66.21 | 17.59146 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Example 1, Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands in front of the lens (position A in figure 1). The text prints no distance.
- The table prints no number for D8. It is 2.10, the rest of the printed sum of all distances,
  16.89. The focal length then follows to 0.02 percent.
- The table was read by an AI from the text of the patent and traced before it was taken.
