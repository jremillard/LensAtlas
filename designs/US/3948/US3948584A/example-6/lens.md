# Camera lens, 5 elements, 1 mm, f/1.5

- lens: US3948584A/example-6
- source: US3948584A
- example: Example 6 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High speed lens having short back focus and
compact rear member". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/1.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.097825 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.49217 | 0.08804 | 1.6228 / 56.93 | element 1 |
| 2 | 23.8013 | 0.01129 | air |  |
| 3 | 0.37985 | 0.09933 | 1.6228 / 56.93 | element 2 |
| 4 | 0.92045 | 0.02483 | air |  |
| 5 | 4.23194 | 0.11611 | 1.7552 / 27.58 | element 3 |
| 6 | 0.21516 | 0.19565 | air |  |
| 7 | -0.28902 | 0.05192 | 1.6223 / 53.19 | element 4 |
| 8 | -0.44822 | 0.00075 | air |  |
| 9 | 1.61342 | 0.03762 | 1.66672 / 48.42 | element 5 |
| 10 | -0.46132 | 0.452 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 0.452 | mm | 0.006 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent marks this space as the central one, CS, where the diaphragm stands.
- The table was read by an AI from the text of the patent and traced before it was taken.
