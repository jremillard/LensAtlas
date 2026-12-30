# Camera lens, 7 elements, 7.5 to 15 mm, f/2

- lens: US5319405A/photographic-lens-200-2
- source: US5319405A
- example: Second Numerical Example of Photographic Lens 200, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.5 to 15
- f_number: 2
- half_field_deg: 28.05 to 14.93
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Camera system". It has 7 elements with
spherical surfaces only. The focal length is 7.5 to 15 mm at f/2, with a half field of 28.05 to
14.93 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d17 |
|---|---|---|---|---|---|---|
| 1 | 7.5 | 2 | 28.05 | 18.29 | 2.28 | 2.020655 |
| 2 | 11.25 | 2 | not given | 6.62 | 11.21 | 2.020587 |
| 3 | 15 | 2 | 14.93 | 0.79 | 20.14 | 2.019877 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45 | 1.8 | 1.69680 / 55.5 | element 1 |
| 2 | 69.73 | d2 | air |  |
| 3 | 120 | 3 | 1.69680 / 55.5 | element 2 |
| 4 | -60 | 0.2 | air |  |
| 5 | 50 | 3 | 1.69680 / 55.5 | element 3 |
| 6 | -72.47 | d6 | air |  |
| 7 | -35 | 1.8 | 1.51633 / 64.1 | element 4 |
| 8 | 46.41 | 0.8 | air |  |
| 9 | infinity | 0.99 | air | stop |
| 10 | 7.48 | 1.9 | 1.77250 / 49.6 | element 5 |
| 11 | infinity | 1.07 | air |  |
| 12 | -12.83 | 1.07 | 1.80518 / 25.4 | element 6 |
| 13 | 10.69 | 0.53 | air |  |
| 14 | 18.17 | 2.14 | 1.83400 / 37.2 | element 7 |
| 15 | -9.19 | 1.07 | air |  |
| 16 | infinity | 6.42 | 1.51633 / 64.1 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.03 | printed | lens table of Second Numerical Example of Photographic Lens 200 in text.md |
| f_2 | focal length | position 2 | 11.25 | mm | 0.045 | printed | lens table of Second Numerical Example of Photographic Lens 200 in text.md |
| f_3 | focal length | position 3 | 15 | mm | 0.06 | printed | lens table of Second Numerical Example of Photographic Lens 200 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
