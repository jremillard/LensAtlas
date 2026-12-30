# Zoom lens, 13 elements, 36 to 97 mm, f/3.2 to 4.1

- lens: US4348082A/example-2
- source: US4348082A
- example: Example 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 97
- f_number: 3.2 to 4.1
- half_field_deg: 32.5 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogalu Kogyo Kabushiki Kaisha from the patent "Zoom lens having high zoom ratio
including wide angle range". It has 13 elements with spherical surfaces only. The focal length is 36
to 97 mm at f/3.2 to 4.1, with a half field of 32.5 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d24 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.2 | 32.5 | 2.84 | 24.1 | 53.44 |
| 2 | 70 | 3.8 | not given | 16.85 | 10.09 | 66.25 |
| 3 | 97 | 4.1 | 12 | 23.04 | 3.9 | 72.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.985 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 44.35 | 10.91 | 1.6968 / 55.5 | element 2 |
| 3 | -1099.062 | 0.22 | air |  |
| 4 | 74.549 | 3.35 | 1.6968 / 55.5 | element 3 |
| 5 | 139.314 | d5 | air |  |
| 6 | 144.04 | 1.45 | 1.83481 / 42.7 | element 4 |
| 7 | 26.694 | 4.8 | air |  |
| 8 | -48.775 | 1.39 | 1.6968 / 55.5 | element 5 |
| 9 | 20.637 | 1.99 | air |  |
| 10 | 25.473 | 3 | 1.80518 / 25.4 | element 6 |
| 11 | 153.914 | d11 | air |  |
| 12 | -72.765 | 2.21 | 1.51454 / 54.7 | element 7 |
| 13 | -45.529 | 0.28 | air |  |
| 14 | 162.963 | 2.42 | 1.60342 / 38 | element 8 |
| 15 | -76.128 | 0.1 | air |  |
| 16 | 23.129 | 3.58 | 1.8061 / 40.9 | element 9 |
| 17 | 241.235 | 1.41 | air |  |
| 18 | -92.314 | 2 | 1.80518 / 25.4 | element 10 |
| 19 | 33.456 | 5.23 | air |  |
| 20 | 166.725 | 1.2 | 1.8061 / 40.9 | element 11 |
| 21 | 20.127 | 5.57 | 1.51633 / 64.1 | element 12 |
| 22 | -27.874 | 0.27 | air |  |
| 23 | -76.278 | 2.35 | 1.64 / 60.1 | element 13 |
| 24 | -51.349 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 53.44 | mm | 0.216 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 66.25 | mm | 0.42 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 72.51 | mm | 0.582 | printed | Example 2 in text.md |
| f_g1 | focal length, surfaces 1 to 5 |  | 82.407 | mm | 0.3296 | printed | lens table of Example 2 in text.md |
| f_g2 | focal length, surfaces 6 to 11 |  | -21.776 | mm | 0.0871 | printed | lens table of Example 2 in text.md |
| f_g3 | focal length, surfaces 12 to 24 |  | 35.061 | mm | 0.1402 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two misprints of the patent text are corrected here: the radius of surface 22 is -27.874, the
  patent text has 27.874; the space d11 at position 2 is 10.09, the patent text has 9.09. With this
  number the printed focal lengths and back focuses follow at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
