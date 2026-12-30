# Camera lens, 6 elements, 1 mm, f/1.7

- lens: US3948584A/example-3
- source: US3948584A
- example: Example 3 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.7
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High speed lens having short back focus and
compact rear member". It has 6 elements with spherical surfaces only. The focal length is 1 mm at
f/1.7, with a half field of 12.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.10625 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.6826 | 0.1356 | 1.651 | element 1 |
| 2 | 132.05 | 0.0014 | air |  |
| 3 | 0.4695 | 0.1156 | 1.651 | element 2 |
| 4 | 1.1055 | 0.0283 | air |  |
| 5 | 4.3065 | 0.1415 | 1.755 | element 3 |
| 6 | 0.2837 | 0.2125 | air |  |
| 7 | -0.373 | 0.0153 | 1.581 | element 4 |
| 8 | 0.777 | 0.085 | 1.744 | element 5 |
| 9 | -0.4763 | 0.0012 | air |  |
| 10 | 1.1378 | 0.047 | 1.691 | element 6 |
| 11 | -1.87793 | 0.4654 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 0.4654 | mm | 0.006 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent marks this space as the central one, CS, where the diaphragm stands.
- The table was read by an AI from the text of the patent and traced before it was taken.
