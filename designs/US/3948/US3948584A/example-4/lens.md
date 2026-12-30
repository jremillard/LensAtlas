# Camera lens, 6 elements, 1 mm, f/1.5

- lens: US3948584A/example-4
- source: US3948584A
- example: Example 4 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.5
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High speed lens having short back focus and
compact rear member". It has 6 elements with spherical surfaces only. The focal length is 1 mm at
f/1.5, with a half field of 13 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.09065 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6812 | 0.1295 | 1.651 | element 1 |
| 2 | infinity | 0.0012 | air |  |
| 3 | 0.4652 | 0.1224 | 1.651 | element 2 |
| 4 | 1.0953 | 0.0294 | air |  |
| 5 | 5.1825 | 0.126 | 1.762 | element 3 |
| 6 | 0.2916 | 0.1813 | air |  |
| 7 | -0.43607 | 0.0165 | 1.575 | element 4 |
| 8 | 0.711 | 0.0895 | 1.744 | element 5 |
| 9 | -0.5072 | 0.0236 | air |  |
| 10 | 0.9833 | 0.0624 | 1.713 | element 6 |
| 11 | -11.771 | 0.451 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 0.451 | mm | 0.006 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent marks this space as the central one, CS, where the diaphragm stands.
- The table was read by an AI from the text of the patent and traced before it was taken.
