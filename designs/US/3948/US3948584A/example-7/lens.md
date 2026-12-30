# Camera lens, 5 elements, 1 mm, f/2

- lens: US3948584A/example-7
- source: US3948584A
- example: Example 7 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High speed lens having short back focus and
compact rear member". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0905 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.4871 | 0.1022 | 1.62299 / 58.06 | element 1 |
| 2 | 205.47 | 0.00798 | air |  |
| 3 | 0.3663 | 0.09842 | 1.62299 / 58.06 | element 2 |
| 4 | 0.8658 | 0.02205 | air |  |
| 5 | 4.4886 | 0.11375 | 1.7552 / 27.58 | element 3 |
| 6 | 0.21617 | 0.181 | air |  |
| 7 | -0.4408 | 0.03755 | 1.74 / 28.2 | element 4 |
| 8 | -0.7105 | 0.0186 | air |  |
| 9 | 1.1633 | 0.02352 | 1.64769 / 33.86 | element 5 |
| 10 | -0.56907 | 0.4233 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 0.4233 | mm | 0.006 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent marks this space as the central one, CS, where the diaphragm stands.
- The table was read by an AI from the text of the patent and traced before it was taken.
