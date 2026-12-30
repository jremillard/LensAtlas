# Zoom lens, 8 elements, 33.181 to 39.1 mm, f/2.8

- lens: US4185893A/example-iii
- source: US4185893A
- example: EXAMPLE III in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 33.181 to 39.1
- f_number: 2.8
- half_field_deg: 33.6 to 28.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lenses". It has 8 elements
with spherical surfaces only. The focal length is 33.181 to 39.1 mm at f/2.8, with a half field of
33.6 to 28.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 7. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 33.181 | 2.8 | 33.6 | 14.8 | 37.073 |
| 2 | 39.1 | 2.8 | 28.9 | 6.74 | 40.776 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.4 | 1.5 | 1.8061 / 40.9 | element 1 |
| 2 | 19.38 | 5.75 | air |  |
| 3 | -423 | 1.5 | 1.62041 / 60.3 | element 2 |
| 4 | 91.64 | 2.4 | air |  |
| 5 | 28.5 | 2.47 | 1.80518 / 25.4 | element 3 |
| 6 | 49.138 | d6 | air |  |
| 7 | 74.8 | 3.1 | 1.7725 / 49.6 | element 4 |
| 8 | -51.555 | 0.1 | air |  |
| 9 | 20 | 2.79 | 1.686 / 49.2 | element 5 |
| 10 | 61.864 | 2.95 | air |  |
| 11 | -59.77 | 5.67 | 1.80518 / 25.4 | element 6 |
| 12 | 21.083 | 4.15 | air |  |
| 13 | -49.477 | 2 | 1.6516 / 58.6 | element 7 |
| 14 | -24.406 | 0.69 | air |  |
| 15 | -123.305 | 2.55 | 1.58913 / 61.6 | element 8 |
| 16 | -28.909 | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.181 | mm | 0.133 | printed | EXAMPLE III in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.073 | mm | 0.16 | printed | EXAMPLE III in text.md |
| f_2 | focal length | position 2 | 39.1 | mm | 0.156 | printed | EXAMPLE III in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 40.776 | mm | 0.16 | printed | EXAMPLE III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated values are 0.3 to 0.4 % longer than printed at both ends of the zoom range. Several
  small changes would explain this, so everything is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Doubtful value** `f_2` (calculated 39.269): the reason is given in the notes above.
