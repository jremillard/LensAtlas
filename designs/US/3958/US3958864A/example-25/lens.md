# Camera lens, 10 elements, 1 mm, f/2.4

- lens: US3958864A/example-25
- source: US3958864A
- example: Example 25 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 10 elements with spherical surfaces only. The focal length is 1 mm at f/2.4,
with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.063 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.98 | 0.065 | 1.621 | element 1 |
| 2 | 0.79 | 0.31 | air |  |
| 3 | -6.8 | 0.285 | 1.688 | element 2 |
| 4 | -3.4 | 0.005 | air |  |
| 5 | 1 | 0.065 | 1.785 | element 3 |
| 6 | 0.581 | 0.27 | air |  |
| 7 | 1 | 0.155 | 1.744 | element 4 |
| 8 | -5.5 | 0.1053 | air |  |
| 9 | -3.4 | 0.125 | 1.744 | element 5 |
| 10 | -1.63 | 0.116 | 1.64 | element 6 |
| 11 | -1.146 | 0.08 | air |  |
| 12 | 1.146 | 0.078 | 1.691 | element 7 |
| 13 | 1.32 | 0.126 | air |  |
| 14 | -0.7556 | 0.042 | 1.847 | element 8 |
| 15 | 2.1873 | 0.065 | air |  |
| 16 | -1.7545 | 0.1225 | 1.713 | element 9 |
| 17 | -0.6594 | 0.0025 | air |  |
| 18 | 7.0504 | 0.1525 | 1.744 | element 10 |
| 19 | -1.398065 | 1.2598 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 25 in text.md |
| bf | paraxial focus from the last surface |  | 1.2598 | mm | 0.006 | printed | Example 25 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
