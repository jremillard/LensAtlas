# Zoom lens, 13 elements, 12.24 to 39.14 mm, f/2 to 2.5

- lens: US4991942A/example-3
- source: US4991942A
- example: Example 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 39.14
- f_number: 2 to 2.5
- half_field_deg: 24.2 to 8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 13 elements with spherical
surfaces only. The focal length is 12.24 to 39.14 mm at f/2 to 2.5, with a half field of 24.2 to 8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 2 | 24.2 | 1.38 | 17.54 | 6.3 | 5 | 4.27 |
| 2 | 20.9 | not given | not given | 9.41 | 9.52 | 3.96 | 7.33 | 4.27 |
| 3 | 39.14 | 2.5 | 8 | 17.43 | 1.49 | 1.47 | 9.82 | 4.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.26 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 49.96 | 5.2 | 1.51633 / 64.1 | element 2 |
| 3 | -84.17 | 0.2 | air |  |
| 4 | 28.66 | 3.2 | 1.60311 / 60.7 | element 3 |
| 5 | 64.85 | d5 | air |  |
| 6 | 35.98 | 1 | 1.8061 / 40.9 | element 4 |
| 7 | 15.08 | 3.16 | air |  |
| 8 | -23.81 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 15.58 | 1.18 | air |  |
| 10 | 18.94 | 3 | 1.84666 / 23.9 | element 6 |
| 11 | 570.7 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 36.67 | 1 | 1.7552 / 27.5 | element 7 |
| 14 | 19.37 | 0.5 | air |  |
| 15 | 24.46 | 2.5 | 1.7725 / 49.6 | element 8 |
| 16 | -59.11 | 0.15 | air |  |
| 17 | 11.81 | 3 | 1.7725 / 49.6 | element 9 |
| 18 | 59.51 | 2.34 | air |  |
| 19 | -221.31 | 3 | 1.80518 / 25.4 | element 10 |
| 20 | 9.45 | 2.23 | air |  |
| 21 | -88.3 | 2 | 1.60311 / 60.7 | element 11 |
| 22 | -18.24 | 0.15 | air |  |
| 23 | 17.36 | 2.5 | 1.697 / 48.5 | element 12 |
| 24 | 54.87 | d24 | air |  |
| 25 | infinity | 7.3 | 1.51633 / 64.1 | element 13 |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.27 | mm | 0.07344 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 20.9 | mm | 0.0836 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.27 | mm | 0.1254 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 39.14 | mm | 0.157 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.27 | mm | 0.23484 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 21 is printed as -38.30. With -88.30 the printed focal length of the third
  group, 17.97, the focal lengths and the back focus 4.27 follow at all positions.
- Surfaces 25 and 26 stand for a low-pass and infrared filter.
- The table was read by an AI from the text of the patent and traced before it was taken.
