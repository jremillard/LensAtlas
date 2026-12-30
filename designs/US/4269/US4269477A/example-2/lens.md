# Camera lens, 6 elements, 1 mm, f/9

- lens: US4269477A/example-2
- source: US4269477A
- example: Example 2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 9
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Symmetrical objective". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/9, with a half field of
36 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.04575 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.1397 | 0.0299 | 1.58913 / 61.1 | element 1 |
| 2 | 0.2167 | 0.0054 | air |  |
| 3 | 0.2552 | 0.0077 | 1.56138 / 42.8 | element 2 |
| 4 | 0.1231 | 0.0162 | air |  |
| 5 | 0.2379 | 0.0096 | 1.58913 / 61.1 | element 3 |
| 6 | 0.4042 | 0.0915 | air |  |
| 7 | -0.4042 | 0.0096 | 1.58913 / 61.1 | element 4 |
| 8 | -0.2379 | 0.0162 | air |  |
| 9 | -0.1231 | 0.0077 | 1.56138 / 42.8 | element 5 |
| 10 | -0.2552 | 0.0054 | air |  |
| 11 | -0.2167 | 0.0299 | 1.58913 / 61.1 | element 6 |
| 12 | -0.1397 | 0.8831025 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the lens is symmetrical about this plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
