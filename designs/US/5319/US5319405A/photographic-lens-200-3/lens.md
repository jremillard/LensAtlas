# Camera lens, 7 elements, 7.52 to 12.15 mm, f/2

- lens: US5319405A/photographic-lens-200-3
- source: US5319405A
- example: Third Numerical Example of Photographic Lens 200, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.52 to 12.15
- f_number: 2
- half_field_deg: 28 to 18.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Camera system". It has 7 elements with
spherical surfaces only. The focal length is 7.52 to 12.15 mm at f/2, with a half field of 28 to
18.2 degrees. The table gives 3 positions.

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
| 1 | 7.52 | 2 | 28 | 14.34 | 2.15 | 5 | 1.856072 |
| 2 | 9.84 | 2 | not given | 6.1 | 7.65 | 3 | 1.855906 |
| 3 | 12.15 | 2 | 18.2 | 1 | 13.15 | 1 | 1.855762 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45 | 1.8 | 1.69680 / 55.5 | element 1 |
| 2 | 91.13 | d2 | air |  |
| 3 | 80 | 3 | 1.69680 / 55.5 | element 2 |
| 4 | -70 | 0.2 | air |  |
| 5 | 55 | 3 | 1.69680 / 55.5 | element 3 |
| 6 | -71.21 | d6 | air |  |
| 7 | -35 | 1.8 | 1.51633 / 64.1 | element 4 |
| 8 | 46.41 | d8 | air |  |
| 9 | infinity | 0.9 | air | stop |
| 10 | 6.8 | 1.72 | 1.77250 / 49.6 | element 5 |
| 11 | infinity | 0.97 | air |  |
| 12 | -11.66 | 0.97 | 1.80518 / 25.4 | element 6 |
| 13 | 9.72 | 0.49 | air |  |
| 14 | 16.52 | 1.94 | 1.83400 / 37.2 | element 7 |
| 15 | -8.36 | 0.97 | air |  |
| 16 | infinity | 5.83 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.52 | mm | 0.0301 | printed | lens table of Third Numerical Example of Photographic Lens 200 in text.md |
| f_2 | focal length | position 2 | 9.84 | mm | 0.0394 | printed | lens table of Third Numerical Example of Photographic Lens 200 in text.md |
| f_3 | focal length | position 3 | 12.15 | mm | 0.0486 | printed | lens table of Third Numerical Example of Photographic Lens 200 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
