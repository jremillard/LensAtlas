# Camera lens, 7 elements, 7.58 to 14.4 mm, f/2

- lens: US5319405A/photographic-lens-200-1
- source: US5319405A
- example: First Numerical Example of Photographic Lens 200, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.58 to 14.4
- f_number: 2
- half_field_deg: 27.8 to 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Camera system". It has 7 elements with
spherical surfaces only. The focal length is 7.58 to 14.4 mm at f/2, with a half field of 27.8 to
15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 7.58 | 2 | 27.8 | 18.4 | 2.15 | 1 | 2.051005 |
| 2 | 10.61 | 2 | not given | 8.4 | 9.29 | 3.86 | 2.051276 |
| 3 | 14.4 | 2 | 15.5 | 1.82 | 18.22 | 1.51 | 2.051432 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45 | 1.8 | 1.69680 / 55.5 | element 1 |
| 2 | 69.73 | d2 | air |  |
| 3 | 80 | 3 | 1.69680 / 55.5 | element 2 |
| 4 | -70 | 0.2 | air |  |
| 5 | 55 | 3 | 1.69680 / 55.5 | element 3 |
| 6 | -71.21 | d6 | air |  |
| 7 | -35 | 1.8 | 1.51633 / 64.1 | element 4 |
| 8 | 46.41 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 7.56 | 1.92 | 1.77250 / 49.6 | element 5 |
| 11 | infinity | 1.08 | air |  |
| 12 | -12.96 | 1.08 | 1.80518 / 25.4 | element 6 |
| 13 | 10.8 | 0.54 | air |  |
| 14 | 18.36 | 2.16 | 1.83400 / 37.2 | element 7 |
| 15 | -9.28 | 1.08 | air |  |
| 16 | infinity | 6.48 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.58 | mm | 0.0303 | printed | lens table of First Numerical Example of Photographic Lens 200 in text.md |
| f_2 | focal length | position 2 | 10.61 | mm | 0.0424 | printed | lens table of First Numerical Example of Photographic Lens 200 in text.md |
| f_3 | focal length | position 3 | 14.4 | mm | 0.0576 | printed | lens table of First Numerical Example of Photographic Lens 200 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
