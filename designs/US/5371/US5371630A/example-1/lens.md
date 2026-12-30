# Zoom lens, 13 elements, 6.2 to 36 mm, f/1.2

- lens: US5371630A/example-1
- source: US5371630A
- example: Example 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 36
- f_number: 1.2
- half_field_deg: 25.6 to 4.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kabushiki Kaisha from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 6.2 to 36 mm at f/1.2, with a half field of 25.6
to 4.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | d5 | d11 | d13 | d29 |
|---|---|---|---|---|---|---|
| 1 | 6.2 | 25.6 | 0.8 | 16.57 | 3.94 | 4.49 |
| 2 | 15 | 10.9 | 11.54 | 4.36 | 5.41 | 4.49 |
| 3 | 36 | 4.6 | 17.78 | 2.21 | 1.32 | 4.49 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.369 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 28.678 | 5.04 | 1.60311 / 60.7 | element 2 |
| 3 | -229.66 | 0.1 | air |  |
| 4 | 23.038 | 3.68 | 1.6968 / 55.5 | element 3 |
| 5 | 63.854 | d5 | air |  |
| 6 | 43.42 | 1 | 1.804 / 46.6 | element 4 |
| 7 | 7.099 | 3.8 | air |  |
| 8 | -18.601 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 34.672 | 0.1 | air |  |
| 10 | 16.838 | 2.31 | 1.84666 / 23.8 | element 6 |
| 11 | -205.737 | d11 | air |  |
| 12 | -20.181 | 1 | 1.6 / 56.7 | element 7 |
| 13 | 247.278 | d13 | air |  |
| 14 | infinity | 3.35 | 1.7725 / 49.6 | element 8 |
| 15 | -15.386 | 0.1 | air |  |
| 16 | 16.28 | 2.38 | 1.7725 / 49.6 | element 9 |
| 17 | -243.152 | 1.52 | air |  |
| 18 | -17.512 | 1 | 1.84666 / 23.8 | element 10 |
| 19 | -108.58 | 1.2 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 | filter or cover plate |
| 21 | infinity | 4.57 | air |  |
| 22 | 18.667 | 2.09 | 1.77 / 43.5 | element 11 |
| 23 | -34.751 | 0.1 | air |  |
| 24 | 29.852 | 0.8 | 1.84666 / 23.8 | element 12 |
| 25 | 7.512 | 1.11 | air |  |
| 26 | 15.462 | 1.55 | 1.7725 / 49.6 | element 13 |
| 27 | -43.592 | 1.9 | air |  |
| 28 | infinity | 4.7 | 1.51633 / 64.1 | filter or cover plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.0248 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.49 | mm | 0.0372 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 4.49 | mm | 0.09 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 36 | mm | 0.144 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 4.49 | mm | 0.216 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the flat plate in the fourth lens group stands at the position of the
  diaphragm.
- Misprint corrected: the space d11 at the short end is 16.57, the patent text has 16.97. With it d5
  + d11 + d13 is 21.31 at all three positions, the printed focal length of 6.20 mm follows and the
  image stays in place.
- The table was read by an AI from the text of the patent and traced before it was taken.
