# Camera lens, 9 elements, 1 mm, f/2.7

- lens: US3958864A/example-24
- source: US3958864A
- example: Example 24 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.7
- half_field_deg: 36.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2.7,
with a half field of 36.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.047932 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.62159 | 0.063046 | 1.6068 | element 1 |
| 2 | 0.64757 | 0.362879 | air |  |
| 3 | -1.64088 | 0.236511 | 1.58011 | element 2 |
| 4 | -1.31742 | 0.1182 | air |  |
| 5 | 1.71672 | 0.065687 | 1.744 | element 3 |
| 6 | 0.6637 | 0.252496 | air |  |
| 7 | 1.02061 | 0.114153 | 1.74065 | element 4 |
| 8 | 7.24185 | 0.086283 | air |  |
| 9 | 1.01327 | 0.323684 | 1.67899 | element 5 |
| 10 | -1.31283 | 0.095864 | air |  |
| 11 | -0.82499 | 0.099192 | 1.49124 | element 6 |
| 12 | 0.92996 | 0.050803 | air |  |
| 13 | -7.45722 | 0.037581 | 1.80512 | element 7 |
| 14 | 0.6739 | 0.134041 | 1.51009 | element 8 |
| 15 | -0.72708 | 0.002135 | air |  |
| 16 | 240.7509 | 0.068098 | 1.70138 | element 9 |
| 17 | -1.62238 | 1.3558 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 24 in text.md |
| bf | paraxial focus from the last surface |  | 1.3558 | mm | 0.006 | printed | Example 24 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness d1 is printed as 0.63046. Used: 0.063046. Radius R5 (surface 11) is printed as
  +0.82499. Used: -0.82499. With both the focal length is 1.0000 and the image distance is the
  printed one.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
