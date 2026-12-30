# Camera lens, 5 elements, 1 mm, f/1.4

- lens: US3948584A/example-11
- source: US3948584A
- example: Example 11 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High speed lens having short back focus and
compact rear member". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.101656 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.61147 | 0.146058 | 1.713 / 53.85 | element 1 |
| 2 | 7.16432 | 0.001753 | air |  |
| 3 | 0.4753 | 0.094879 | 1.713 / 53.85 | element 2 |
| 4 | 0.962 | 0.032483 | air |  |
| 5 | 3.803 | 0.137294 | 1.7618 / 26.95 | element 3 |
| 6 | 0.2692 | 0.203312 | air |  |
| 7 | -0.37217 | 0.077119 | 1.80518 / 25.43 | element 4 |
| 8 | -0.48568 | 0.003622 | air |  |
| 9 | 1.01184 | 0.058423 | 1.713 / 53.85 | element 5 |
| 10 | -0.80374 | 0.4593 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 11 in text.md |
| bf | paraxial focus from the last surface |  | 0.4593 | mm | 0.006 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent marks this space as the central one, CS, where the diaphragm stands.
- The table was read by an AI from the text of the patent and traced before it was taken.
