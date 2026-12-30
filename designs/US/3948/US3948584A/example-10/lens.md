# Camera lens, 6 elements, 1 mm, f/1.4

- lens: US3948584A/example-10
- source: US3948584A
- example: Example 10 in text.md
- type: camera lens
- elements: 6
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
compact rear member". It has 6 elements with spherical surfaces only. The focal length is 1 mm at
f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.098738 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.68028 | 0.138703 | 1.6516 / 58.49 | element 1 |
| 2 | 14.3757 | 0.002351 | air |  |
| 3 | 0.48509 | 0.128124 | 1.6516 / 58.49 | element 2 |
| 4 | 1.32841 | 0.032912 | air |  |
| 5 | 12.1071 | 0.115194 | 1.7495 / 34.94 | element 3 |
| 6 | -0.65625 | 0.039965 | 1.69895 / 30.06 | element 4 |
| 7 | 0.25752 | 0.197475 | air |  |
| 8 | -0.26696 | 0.045842 | 1.74 / 28.2 | element 5 |
| 9 | -0.34593 | 0.002351 | air |  |
| 10 | 1.50129 | 0.088158 | 1.72 / 50.42 | element 6 |
| 11 | -0.54823 | 0.4415 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 10 in text.md |
| bf | paraxial focus from the last surface |  | 0.4415 | mm | 0.006 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent marks this space as the central one, CS, where the diaphragm stands.
- The table was read by an AI from the text of the patent and traced before it was taken.
