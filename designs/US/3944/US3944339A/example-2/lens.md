# Camera lens, 5 elements, 26 mm, f/1.8

- lens: US3944339A/example-2
- source: US3944339A
- example: Example 2, Table 3 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26
- f_number: 1.8
- half_field_deg: 22.35
- wavelength_um: 0.5876
- reading: AI

## Description

A fast camera lens by Canon for a shutter and diaphragm in front of the lens instead of inside it,
for small movie or pocket cameras. It has five elements. The focal length is 26 mm at f/1.8.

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
| 1 | 16.333 | 5 | 1.7859 / 44.2 | element 1 |
| 2 | -43.284 | 1 | 1.7552 / 27.5 | element 2 |
| 3 | 123.054 | 3.88 | air |  |
| 4 | -18.019 | 1.97 | 1.7552 / 27.5 | element 3 |
| 5 | 20.84 | 1.4 | air |  |
| 6 | -26.607 | 3.1 | 1.7725 / 49.6 | element 4 |
| 7 | -12.558 | 0.1 | air |  |
| 8 | 21.232 | 3 | 1.7859 / 44.2 | element 5 |
| 9 | 119.791 | 16.54864 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26 | mm | 0.104 | printed | Example 2, Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands in front of the lens (position A in figure 1). The text prints no distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
