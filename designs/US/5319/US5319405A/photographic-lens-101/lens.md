# Camera lens, 11 elements, 40.64 to 151.91 mm, f/3.5 to 9

- lens: US5319405A/photographic-lens-101
- source: US5319405A
- example: Photographic Lens 101, f 40.64 to 151.91, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.64 to 151.91
- f_number: 3.5 to 9
- half_field_deg: 28.05 to 8.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Camera system". It has 11 elements with
spherical surfaces only. The focal length is 40.64 to 151.91 mm at f/3.5 to 9, with a half field of
28.05 to 8.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d16 | d22 |
|---|---|---|---|---|---|---|
| 1 | 40.64 | 3.5 | 28.05 | 21.98 | 9.34 | 14.550421 |
| 2 | 66.53 | not given | not given | 11.71 | 5.98 | 32.903237 |
| 3 | 151.91 | 9 | 8.1 | 2.16 | 1.84 | 91.464219 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -80.11 | 1.5 | 1.88300 / 40.8 | element 1 |
| 2 | 29.54 | 1 | air |  |
| 3 | 30.97 | 4 | 1.75604 / 25.0 | element 2 |
| 4 | 257 | d4 | air |  |
| 5 | 3933.61 | 2.73 | 1.49700 / 81.6 | element 3 |
| 6 | -48.78 | 0.16 | air |  |
| 7 | 37.29 | 3.21 | 1.51742 / 52.4 | element 4 |
| 8 | -43.14 | 1.07 | 1.84666 / 23.9 | element 5 |
| 9 | -319.03 | 0.16 | air |  |
| 10 | 14.79 | 3.78 | 1.61700 / 62.8 | element 6 |
| 11 | 58.58 | 2.63 | air |  |
| 12 | infinity | 0.72 | air | stop |
| 13 | -166.77 | 1.98 | 1.83400 / 37.2 | element 7 |
| 14 | 14.41 | 1.25 | air |  |
| 15 | 26.49 | 2.73 | 1.62045 / 38.1 | element 8 |
| 16 | -37.73 | d16 | air |  |
| 17 | -52.47 | 3 | 1.59270 / 35.3 | element 9 |
| 18 | -18.1 | 2.44 | air |  |
| 19 | -17.55 | 1.2 | 1.72916 / 54.7 | element 10 |
| 20 | -61.72 | 5.26 | air |  |
| 21 | -15.45 | 1.2 | 1.48749 / 70.2 | element 11 |
| 22 | -35.11 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.64 | mm | 0.163 | printed | lens table of Photographic Lens 101, f 40.64 to 151.91 in text.md |
| f_2 | focal length | position 2 | 66.53 | mm | 0.266 | printed | lens table of Photographic Lens 101, f 40.64 to 151.91 in text.md |
| f_3 | focal length | position 3 | 151.91 | mm | 0.608 | printed | lens table of Photographic Lens 101, f 40.64 to 151.91 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.52 | mm | 0.0581 | printed | lens table of Photographic Lens 101, f 40.64 to 151.91 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.84 | mm | 0.131 | printed | lens table of Photographic Lens 101, f 40.64 to 151.91 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 91.2 | mm | 0.365 | printed | lens table of Photographic Lens 101, f 40.64 to 151.91 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
