# Camera lens, 8 elements, 1 mm, f/2.7

- lens: US3958864A/example-1
- source: US3958864A
- example: Example 1 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.7
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/2.7,
with a half field of 35.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.091225 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.285 | 0.0671 | 1.623 | element 1 |
| 2 | 0.8402 | 0.4104 | air |  |
| 3 | -3.5873 | 0.4216 | 1.697 | element 2 |
| 4 | -2.0361 | 0.0825 | air |  |
| 5 | 0.8705 | 0.0608 | 1.744 | element 3 |
| 6 | 0.6098 | 0.32 | air |  |
| 7 | 1.0472 | 0.4897 | 1.744 | element 4 |
| 8 | -1.7786 | 0.205 | 1.6227 | element 5 |
| 9 | -1.2905 | 0.18245 | air |  |
| 10 | -1.0304 | 0.0417 | 1.8467 | element 6 |
| 11 | 1.4005 | 0.0744 | air |  |
| 12 | -1.7081 | 0.1713 | 1.7308 | element 7 |
| 13 | -0.8482 | 0.00355 | air |  |
| 14 | 4.4726 | 0.1295 | 1.729 | element 8 |
| 15 | -1.384946 | 1.2587 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.2587 | mm | 0.006 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
