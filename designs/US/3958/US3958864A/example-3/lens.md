# Camera lens, 8 elements, 1 mm, f/2.3

- lens: US3958864A/example-3
- source: US3958864A
- example: Example 3 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.3
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 8 elements with spherical surfaces only. The focal length is 1 mm at f/2.3,
with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.1093 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0864 | 0.1022 | 1.623 | element 1 |
| 2 | 0.7487 | 0.341 | air |  |
| 3 | -4.384 | 0.2463 | 1.685 | element 2 |
| 4 | -2.2654 | 0.0025 | air |  |
| 5 | 1.0208 | 0.0575 | 1.744 | element 3 |
| 6 | 0.6236 | 0.245 | air |  |
| 7 | 1.0135 | 0.5112 | 1.744 | element 4 |
| 8 | -1.169 | 0.2035 | 1.596 | element 5 |
| 9 | -1.2761 | 0.2186 | air |  |
| 10 | -0.8662 | 0.0407 | 1.847 | element 6 |
| 11 | 1.7584 | 0.0739 | air |  |
| 12 | -1.4808 | 0.1207 | 1.731 | element 7 |
| 13 | -0.7486 | 0.0028 | air |  |
| 14 | 5.15 | 0.1428 | 1.729 | element 8 |
| 15 | -1.11751 | 1.2587 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.2587 | mm | 0.006 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius R5' (surface 11) is printed as -1.7584. Used: +1.7584. With it the focal length is 1.0000
  and the image distance is the printed one.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
