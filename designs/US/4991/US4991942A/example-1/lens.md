# Zoom lens, 12 elements, 12.24 to 39.26 mm, f/2 to 2.5

- lens: US4991942A/example-1
- source: US4991942A
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.24 to 39.26
- f_number: 2 to 2.5
- half_field_deg: 24.2 to 7.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 12.24 to 39.26 mm at f/2 to 2.5, with a half field of 24.2 to
7.95 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.24 | 2 | 24.2 | 2.01 | 17.66 | 6.73 | 5 | 7.61 |
| 2 | 20.79 | not given | not given | 10.11 | 9.56 | 4.31 | 7.43 | 7.61 |
| 3 | 39.26 | 2.5 | 7.95 | 18.21 | 1.46 | 1.51 | 10.22 | 7.61 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.8 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 51.6 | 5.2 | 1.51633 / 64.1 | element 2 |
| 3 | -78.48 | 0.2 | air |  |
| 4 | 30.53 | 3.2 | 1.60311 / 60.7 | element 3 |
| 5 | 71.8 | d5 | air |  |
| 6 | 52.08 | 1 | 1.8061 / 40.9 | element 4 |
| 7 | 16.45 | 2.6 | air |  |
| 8 | -23.16 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 16 | 1.1 | air |  |
| 10 | 19.49 | 3 | 1.84666 / 23.9 | element 6 |
| 11 | -601.48 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 33.16 | 1 | 1.68893 / 31.1 | element 7 |
| 14 | 16.65 | 0.5 | air |  |
| 15 | 33.36 | 2.5 | 1.63854 / 55.4 | element 8 |
| 16 | -33.66 | 0.15 | air |  |
| 17 | 12.01 | 3 | 1.7725 / 49.6 | element 9 |
| 18 | 44.74 | 2.58 | air |  |
| 19 | 163.7 | 3 | 1.80518 / 25.4 | element 10 |
| 20 | 10.56 | 2.71 | air |  |
| 21 | 31.03 | 2.3 | 1.6968 / 55.5 | element 11 |
| 22 | -20.83 | d22 | air |  |
| 23 | infinity | 7.3 | 1.51633 / 64.1 | element 12 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.24 | mm | 0.049 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.61 | mm | 0.07344 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 20.79 | mm | 0.0832 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 7.61 | mm | 0.12474 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 39.26 | mm | 0.157 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 7.61 | mm | 0.23556 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 23 and 24 stand for a low-pass and infrared filter.
- The table was read by an AI from the text of the patent and traced before it was taken.
