# Camera lens, 8 elements, 1 mm, f/2.1

- lens: US3958864A/example-6
- source: US3958864A
- example: Example 6 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 37.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/2.1,
with a half field of 37.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.066018 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.00966 | 0.062399 | 1.62299 / 58.06 | element 1 |
| 2 | 0.78299 | 0.369912 | air |  |
| 3 | -3.39819 | 0.537113 | 1.65844 / 50.88 | element 2 |
| 4 | -2.00966 | 0.002413 | air |  |
| 5 | 0.93057 | 0.10101 | 1.744 / 44.77 | element 3 |
| 6 | 0.61306 | 0.275107 | air |  |
| 7 | 0.91068 | 0.288552 | 1.744 / 44.77 | element 4 |
| 8 | -0.84138 | 0.347848 | 1.63854 / 55.38 | element 5 |
| 9 | -1.80405 | 0.132037 | air |  |
| 10 | -0.92388 | 0.065846 | 1.8466 / 23.82 | element 6 |
| 11 | 1.44334 | 0.061365 | air |  |
| 12 | -3.37381 | 0.163409 | 1.713 / 53.85 | element 7 |
| 13 | -0.78864 | 0.003103 | air |  |
| 14 | 153.991 | 0.131348 | 1.75719 / 47.83 | element 8 |
| 15 | -1.392357 | 1.2583 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 1.2583 | mm | 0.006 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
