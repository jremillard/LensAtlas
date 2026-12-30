# Camera lens, 6 elements, 1 mm, f/1.7

- lens: US3948584A/example-2
- source: US3948584A
- example: Example 2 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High speed lens having short back focus and
compact rear member". It has 6 elements with spherical surfaces only. The focal length is 1 mm at
f/1.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0942 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.755 | 0.1155 | 1.717 | element 1 |
| 2 | 11.06 | 0.0024 | air |  |
| 3 | 0.494 | 0.1163 | 1.691 | element 2 |
| 4 | 1.268 | 0.0415 | air |  |
| 5 | 4.309 | 0.1559 | 1.806 | element 3 |
| 6 | 0.276 | 0.1884 | air |  |
| 7 | -0.284 | 0.0361 | 1.755 | element 4 |
| 8 | -0.3257 | 0.004736 | air |  |
| 9 | 1.383 | 0.098175 | 1.744 | element 5 |
| 10 | -0.3257 | 0.0256 | 1.603 | element 6 |
| 11 | -0.86 | 0.47 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.47 | mm | 0.006 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent marks this space as the central one, CS, where the diaphragm stands.
- The table was read by an AI from the text of the patent and traced before it was taken.
