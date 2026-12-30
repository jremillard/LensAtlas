# Zoom lens, 9 elements, 26 to 31 mm, f/3.5

- lens: US4185893A/example-v
- source: US4185893A
- example: EXAMPLE V in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 26 to 31
- f_number: 3.5
- half_field_deg: 40.5 to 35.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lenses". It has 9 elements
with spherical surfaces only. The focal length is 26 to 31 mm at f/3.5, with a half field of 40.5 to
35.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d18 |
|---|---|---|---|---|---|
| 1 | 26 | 3.5 | 40.5 | 8.08 | 36.37 |
| 2 | 31 | 3.5 | 35.2 | 3.67 | 40.739 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.394 | 2.88 | 1.48749 / 70.1 | element 1 |
| 2 | 207.958 | 0.1 | air |  |
| 3 | 34.288 | 1.16 | 1.804 / 46.6 | element 2 |
| 4 | 12.987 | 6.28 | air |  |
| 5 | -107.69 | 1.2 | 1.6779 / 50.7 | element 3 |
| 6 | 73.301 | 5.23 | air |  |
| 7 | 22.937 | 2.77 | 1.80518 / 25.4 | element 4 |
| 8 | 31.5 | d8 | air |  |
| 9 | 76.441 | 2.77 | 1.8061 / 40.9 | element 5 |
| 10 | -51.242 | 0.1 | air |  |
| 11 | 18.113 | 2.13 | 1.8061 / 40.9 | element 6 |
| 12 | 55.678 | 2.72 | air |  |
| 13 | -46.641 | 4.98 | 1.84666 / 23.9 | element 7 |
| 14 | 19.433 | 1.15 | air |  |
| 15 | -1382.853 | 2.23 | 1.51823 / 59 | element 8 |
| 16 | -17.26 | 0.1 | air |  |
| 17 | -196.186 | 1.74 | 1.51633 / 64.1 | element 9 |
| 18 | -33.448 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26 | mm | 0.104 | printed | EXAMPLE V in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 36.37 | mm | 0.16 | printed | EXAMPLE V in text.md |
| f_2 | focal length | position 2 | 31 | mm | 0.124 | printed | EXAMPLE V in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 40.739 | mm | 0.16 | printed | EXAMPLE V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
