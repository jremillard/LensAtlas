# Camera lens, 9 elements, 1 mm, f/2.3

- lens: US3958864A/example-9
- source: US3958864A
- example: Example 9 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.3
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2.3,
with a half field of 36.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.13014 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8408 | 0.05593 | 1.623 | element 1 |
| 2 | 0.8063 | 0.35616 | air |  |
| 3 | -2.9938 | 0.5424 | 1.6441 | element 2 |
| 4 | -2.1857 | 0.00185 | air |  |
| 5 | 0.9065 | 0.06165 | 1.7845 | element 3 |
| 6 | 0.6183 | 0.30565 | air |  |
| 7 | 0.981 | 0.15517 | 1.744 | element 4 |
| 8 | infinity | 0.102 | air |  |
| 9 | infinity | 0.15517 | 1.744 | element 5 |
| 10 | -0.8015 | 0.0863 | 1.6622 | element 6 |
| 11 | -2.2834 | 0.26028 | air |  |
| 12 | -0.9843 | 0.0427 | 1.8466 | element 7 |
| 13 | 1.6383 | 0.06851 | air |  |
| 14 | -2.127 | 0.096 | 1.7223 | element 8 |
| 15 | -0.78 | 0.00355 | air |  |
| 16 | 9.581 | 0.12044 | 1.772 | element 9 |
| 17 | -1.26031 | 1.2586 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 9 in text.md |
| bf | paraxial focus from the last surface |  | 1.2586 | mm | 0.006 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
