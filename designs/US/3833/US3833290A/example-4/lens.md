# Camera lens, 8 elements, 1 mm, f/3

- lens: US3833290A/example-4
- source: US3833290A
- example: Example 4 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power wide-angle lens". It has 8 elements
with spherical surfaces only. The focal length is 1 mm at f/3, with a half field of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.00725 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1 | 0.04 | 1.695 | element 1 |
| 2 | 0.47 | 0.215 | air |  |
| 3 | 0.715 | 0.572 | 1.805 | element 2 |
| 4 | 0.472 | 0.073 | air |  |
| 5 | 0.6238 | 0.1736 | 1.715 | element 3 |
| 6 | -0.405 | 0.025 | 1.575 | element 4 |
| 7 | 2.45 | 0.0145 | air |  |
| 8 | 2.45 | 0.0405 | 1.465 | element 5 |
| 9 | 0.505 | 0.485 | 1.69 | element 6 |
| 10 | -0.36 | 0.0305 | 1.855 | element 7 |
| 11 | -0.755 | 0.3349 | air |  |
| 12 | -0.435 | 0.0925 | 1.62 | element 8 |
| 13 | -1.4996 | 0.3167 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 0.3167 | mm | 0.006 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that a diaphragm may stand in this space.
- The table was read by an AI from the text of the patent and traced before it was taken.
