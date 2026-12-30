# Camera lens, 10 elements, 1 mm, f/3.8

- lens: US3864026A/example-1
- source: US3864026A
- example: Example 1 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.8
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "Wide angle photographic lens". It has 10
elements with spherical surfaces only. The focal length is 1 mm at f/3.8, with a half field of 44
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.074 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.249 | 0.105 | 1.691 / 54.7 | element 1 |
| 2 | 1.127 | 0.399 | air |  |
| 3 | 2.382 | 0.263 | 1.717 / 29.5 | element 2 |
| 4 | 16.5 | 0.005 | air |  |
| 5 | 1.536 | 0.06 | 1.713 / 53.8 | element 3 |
| 6 | 0.706 | 0.362 | air |  |
| 7 | -5.772 | 0.574 | 1.669 / 45 | element 4 |
| 8 | -0.864 | 0.126 | 1.805 / 25.4 | element 5 |
| 9 | -1.662 | 0.007 | air |  |
| 10 | 1.409 | 0.059 | 1.713 / 53.8 | element 6 |
| 11 | 0.462 | 0.077 | air |  |
| 12 | 0.743 | 0.589 | 1.622 / 36 | element 7 |
| 13 | -0.716 | 0.148 | air |  |
| 14 | -0.815 | 0.144 | 1.805 / 25.4 | element 8 |
| 15 | 2.635 | 0.059 | air |  |
| 16 | -1.482 | 0.134 | 1.504 / 67 | element 9 |
| 17 | -0.545 | 0.003 | air |  |
| 18 | -3.803 | 0.107 | 1.603 / 60.5 | element 10 |
| 19 | -1.064 | 1.928 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.928 | mm | 0.009 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
