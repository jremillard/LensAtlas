# Camera lens, 7 elements, 1 mm, f/1.8

- lens: US3948584A/example-1
- source: US3948584A
- example: Example 1 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.8
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High speed lens having short back focus and
compact rear member". It has 7 elements with spherical surfaces only. The focal length is 1 mm at
f/1.8, with a half field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.103 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.596 | 0.1365 | 1.651 | element 1 |
| 2 | 5.431 | 0.0023 | air |  |
| 3 | 0.473 | 0.1156 | 1.651 | element 2 |
| 4 | 1.175 | 0.03 | air |  |
| 5 | 6.548 | 0.0983 | 1.785 | element 3 |
| 6 | -0.627 | 0.0433 | 1.741 | element 4 |
| 7 | 0.259 | 0.206 | air |  |
| 8 | -0.272 | 0.0551 | 1.805 | element 5 |
| 9 | -0.34 | 0.0023 | air |  |
| 10 | 0.98 | 0.0844 | 1.713 | element 6 |
| 11 | -0.431 | 0.0289 | 1.603 | element 7 |
| 12 | -0.809834 | 0.4556 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.4556 | mm | 0.006 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent marks this space as the central one, CS, where the diaphragm stands.
- The table was read by an AI from the text of the patent and traced before it was taken.
