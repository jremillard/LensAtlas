# Zoom lens, 9 elements, 26 to 31 mm, f/3.5

- lens: US4185893A/example-i
- source: US4185893A
- example: EXAMPLE I in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 26 to 31
- f_number: 3.5
- half_field_deg: 40.6 to 35.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lenses". It has 9 elements
with spherical surfaces only. The focal length is 26 to 31 mm at f/3.5, with a half field of 40.6 to
35.4 degrees. The table gives 2 positions.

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
| 1 | 26 | 3.5 | 40.6 | 5.02 | 36.573 |
| 2 | 31 | 3.5 | 35.4 | 1.669 | 41.692 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.9 | 2.54 | 1.51823 / 59 | element 1 |
| 2 | 1069.19 | 0.1 | air |  |
| 3 | 42.13 | 1.37 | 1.804 / 46.6 | element 2 |
| 4 | 13.703 | 6.45 | air |  |
| 5 | 465 | 1.49 | 1.6779 / 50.7 | element 3 |
| 6 | 28.75 | 5.19 | air |  |
| 7 | 23.27 | 1.82 | 1.7847 / 26.2 | element 4 |
| 8 | 34.7 | d8 | air |  |
| 9 | 56.7 | 4.19 | 1.8061 / 40.9 | element 5 |
| 10 | -59.4 | 0.1 | air |  |
| 11 | 18.093 | 2.31 | 1.8061 / 40.9 | element 6 |
| 12 | 56.517 | 2.37 | air |  |
| 13 | -64.907 | 7.24 | 1.84666 / 23.9 | element 7 |
| 14 | 16.331 | 1.12 | air |  |
| 15 | 43.469 | 2.25 | 1.51823 / 59 | element 8 |
| 16 | -23.588 | 0.1 | air |  |
| 17 | -89.373 | 1.47 | 1.51633 / 64.1 | element 9 |
| 18 | -26.047 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26 | mm | 0.104 | printed | EXAMPLE I in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 36.573 | mm | 0.16 | printed | EXAMPLE I in text.md |
| f_2 | focal length | position 2 | 31 | mm | 0.124 | printed | EXAMPLE I in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 41.692 | mm | 0.16 | printed | EXAMPLE I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
