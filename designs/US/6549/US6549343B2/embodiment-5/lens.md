# Camera lens, 8 elements, 94 mm, f/1.8

- lens: US6549343B2/embodiment-5
- source: US6549343B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity and finite
- focal_length_mm: 94
- f_number: 1.8
- half_field_deg: 12.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Pentax Corporation from the patent "Intermediate telephoto lens system". It has 8
elements with spherical surfaces only. The focal length is 94 mm at f/1.8, with a half field of 12.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | magnification | d12 |
|---|---|---|---|---|---|---|
| 1 | 94 | 1.8 | 12.9 | infinity | 0 | 1.2 |
| 2 | not given | not given | not given | 4775.31 | -0.02 | 3.23 |
| 3 | not given | not given | not given | 564.89 | -0.192 | 20.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.416 | 6.44 | 1.72916 / 54.7 | element 1 |
| 2 | 462.635 | 0.2 | air |  |
| 3 | 43.202 | 13.21 | 1.61800 / 63.4 | element 2 |
| 4 | 207.495 | 4.13 | air |  |
| 5 | 1306.596 | 10.99 | 1.71736 / 29.5 | element 3 |
| 6 | 24.659 | 6.52 | air |  |
| 7 | infinity | 5.21 | air | stop |
| 8 | -38.253 | 2.2 | 1.56732 / 42.8 | element 4 |
| 9 | 34.357 | 7.71 | 1.67790 / 55.3 | element 5 |
| 10 | -65.96 | 0.42 | air |  |
| 11 | 152.37 | 4.46 | 1.80610 / 33.3 | element 6 |
| 12 | -98.173 | d12 | air |  |
| 13 | 71.77 | 2.4 | 1.66680 / 33.0 | element 7 |
| 14 | 45.912 | 6.49 | air |  |
| 15 | 71.293 | 3.78 | 1.54814 / 45.8 | element 8 |
| 16 | 356.017 | 39.63 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 94 | mm | 0.376 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.63 | mm | 0.159 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent prints the space after its surface 11 for infinity, for the magnification -1/50 and for
  the shortest distance, with the magnification -0.192 and the same back focus. The object distances
  were calculated from the printed magnifications. With them the image stays within 0.1 mm of the
  printed back focus.
