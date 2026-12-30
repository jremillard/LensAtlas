# Camera lens, 9 elements, 1 mm, f/2.1

- lens: US3958864A/example-12
- source: US3958864A
- example: Example 12 in text.md
- type: camera lens
- elements: 9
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
angular field". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2.1,
with a half field of 37.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.030555 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.66056 | 0.055207 | 1.63854 / 55.38 | element 1 |
| 2 | 0.74984 | 0.383671 | air |  |
| 3 | -2.25474 | 0.412143 | 1.66446 / 35.84 | element 2 |
| 4 | -1.59625 | 0.001736 | air |  |
| 5 | 1.05161 | 0.079859 | 1.744 / 44.77 | element 3 |
| 6 | 0.72856 | 0.246869 | air |  |
| 7 | 1.10591 | 0.312492 | 1.744 / 44.77 | element 4 |
| 8 | -0.75526 | 0.238189 | 1.60562 / 43.92 | element 5 |
| 9 | 5.66375 | 0.173607 | air |  |
| 10 | 4.69746 | 0.207287 | 1.72 / 50.42 | element 6 |
| 11 | -1.4642 | 0.06111 | air |  |
| 12 | -0.89762 | 0.269785 | 1.80518 / 25.43 | element 7 |
| 13 | 1.67871 | 0.071526 | air |  |
| 14 | -4.37108 | 0.099998 | 1.713 / 53.85 | element 8 |
| 15 | -1.0823 | 0.003472 | air |  |
| 16 | -25.2987 | 0.105206 | 1.78831 / 47.37 | element 9 |
| 17 | -1.25886 | 1.2687 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 12 in text.md |
| bf | paraxial focus from the last surface |  | 1.2687 | mm | 0.006 | printed | Example 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
