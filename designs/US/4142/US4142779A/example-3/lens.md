# Zoom lens, 10 elements, 28.8 to 48.9 mm, f/3.5 to 4.5

- lens: US4142779A/example-3
- source: US4142779A
- example: Example 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 48.9
- f_number: 3.5 to 4.5
- half_field_deg: 38 to 24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 28.8 to 48.9 mm at f/3.5 to 4.5, with a
half field of 38 to 24 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d20 |
|---|---|---|---|---|---|
| 1 | 28.8 | 3.5 | 38 | 26.35 | 38.035 |
| 2 | 40 | 4 | not given | 11.42 | 45.582 |
| 3 | 48.9 | 4.5 | 24 | 4.43 | 51.579 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.2 | 3.5 | 1.58913 / 61.1 | element 1 |
| 2 | -408 | 0.1 | air |  |
| 3 | 178.938 | 1.7 | 1.8061 / 40.9 | element 2 |
| 4 | 18 | 6.02 | air |  |
| 5 | 245.958 | 1.5 | 1.63854 / 55.4 | element 3 |
| 6 | 53.7 | 0.1 | air |  |
| 7 | 25.294 | 3.18 | 1.80518 / 25.4 | element 4 |
| 8 | 60.5 | d8 | air |  |
| 9 | 56.177 | 1.94 | 1.7725 / 49.7 | element 5 |
| 10 | -123.98 | 0.1 | air |  |
| 11 | 17.541 | 2 | 1.7725 / 49.7 | element 6 |
| 12 | 53.2 | 0.77 | air |  |
| 13 | 40.04 | 1.48 | 1.51633 / 64.1 | element 7 |
| 14 | 31.9 | 1.87 | air |  |
| 15 | -85.725 | 2.69 | 1.80518 / 25.4 | element 8 |
| 16 | 17.608 | 2.22 | air |  |
| 17 | 158 | 2.8 | 1.56013 / 47 | element 9 |
| 18 | -23.537 | 0.1 | air |  |
| 19 | -94.05 | 2 | 1.51633 / 64.1 | element 10 |
| 20 | -45.2 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.035 | mm | 0.03 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.582 | mm | 0.03 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 48.9 | mm | 0.196 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 51.579 | mm | 0.03 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
