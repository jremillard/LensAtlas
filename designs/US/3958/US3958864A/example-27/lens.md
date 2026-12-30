# Camera lens, 10 elements, 1 mm, f/2

- lens: US3958864A/example-27
- source: US3958864A
- example: Example 27 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 37.25
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 10 elements with spherical surfaces only. The focal length is 1 mm at f/2,
with a half field of 37.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.063217 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.98647 | 0.064579 | 1.62299 / 58.06 | element 1 |
| 2 | 0.79363 | 0.310662 | air |  |
| 3 | -6.94281 | 0.286521 | 1.68893 / 31.17 | element 2 |
| 4 | -3.5316 | 0.00388 | air |  |
| 5 | 0.97595 | 0.058213 | 1.78443 / 43.9 | element 3 |
| 6 | 0.57542 | 0.268147 | air |  |
| 7 | 1.02113 | 0.157717 | 1.744 / 44.77 | element 4 |
| 8 | -5.43523 | 0.118089 | air |  |
| 9 | -3.44865 | 0.122462 | 1.744 / 44.77 | element 5 |
| 10 | -1.62973 | 0.178071 | 1.6425 / 57.94 | element 6 |
| 11 | -1.04242 | 0.077015 | air |  |
| 12 | 1.3131 | 0.076984 | 1.691 / 54.71 | element 7 |
| 13 | 1.40548 | 0.126435 | air |  |
| 14 | -0.75532 | 0.041384 | 1.84666 / 23.82 | element 8 |
| 15 | 2.18656 | 0.063707 | air |  |
| 16 | -1.75314 | 0.122479 | 1.713 / 53.85 | element 9 |
| 17 | -0.6589 | 0.002217 | air |  |
| 18 | 7.04544 | 0.154131 | 1.744 / 44.77 | element 10 |
| 19 | -1.39672 | 1.2586 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 27 in text.md |
| bf | paraxial focus from the last surface |  | 1.2586 | mm | 0.006 | printed | Example 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
