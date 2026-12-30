# Camera lens, 8 elements, 1 mm, f/2.8

- lens: US3833290A/example-7
- source: US3833290A
- example: Example 7 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power wide-angle lens". It has 8 elements
with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0347 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.8431 | 0.0394 | 1.7352 / 41.58 | element 1 |
| 2 | 0.4845 | 0.458 | air |  |
| 3 | 0.5436 | 0.1803 | 1.80518 / 25.43 | element 2 |
| 4 | 0.4443 | 0.0821 | air |  |
| 5 | 0.946 | 0.2202 | 1.78831 / 47.37 | element 3 |
| 6 | -0.4845 | 0.1067 | 1.6398 / 34.6 | element 4 |
| 7 | 2.1179 | 0.0694 | air |  |
| 8 | 5.8838 | 0.0495 | 1.4645 / 65.7 | element 5 |
| 9 | 0.4845 | 0.5396 | 1.68273 / 44.51 | element 6 |
| 10 | -0.3821 | 0.0495 | 1.84666 / 23.82 | element 7 |
| 11 | -0.8133 | 0.3523 | air |  |
| 12 | -0.4607 | 0.0329 | 1.713 / 53.85 | element 8 |
| 13 | -0.9598 | 0.3692 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 0.3692 | mm | 0.006 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that a diaphragm may stand in this space.
- The table was read by an AI from the text of the patent and traced before it was taken.
