# Zoom lens, 9 elements, 24.507 to 34.2 mm, f/3.5 to 4.5

- lens: US4142779A/example-4
- source: US4142779A
- example: Example 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.507 to 34.2
- f_number: 3.5 to 4.5
- half_field_deg: 42 to 32
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements with spherical surfaces only. The focal length is 24.507 to 34.2 mm at f/3.5 to 4.5, with a
half field of 42 to 32 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d18 |
|---|---|---|---|---|---|
| 1 | 24.507 | 3.5 | 42 | 19.014 | 36.624 |
| 2 | 28 | 4 | not given | 12.834 | 39.259 |
| 3 | 34.2 | 4.5 | 32 | 4.973 | 43.937 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 97.236 | 3.3 | 1.58913 / 61.1 | element 1 |
| 2 | 1802.053 | 0.1 | air |  |
| 3 | 60.645 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 16.748 | 7.64 | air |  |
| 5 | -3569.993 | 1.2 | 1.6779 / 50.7 | element 3 |
| 6 | 48.437 | 2.62 | air |  |
| 7 | 27.575 | 2.74 | 1.80518 / 25.4 | element 4 |
| 8 | 57.94 | d8 | air |  |
| 9 | 66.935 | 6.02 | 1.8061 / 40.9 | element 5 |
| 10 | -92.61 | 0.27 | air |  |
| 11 | 18.79 | 2.99 | 1.8061 / 40.9 | element 6 |
| 12 | 58.296 | 1.83 | air |  |
| 13 | -64.109 | 3.95 | 1.84666 / 23.9 | element 7 |
| 14 | 20 | 2.87 | air |  |
| 15 | -89.868 | 2.25 | 1.50977 / 62.1 | element 8 |
| 16 | -23.044 | 0.27 | air |  |
| 17 | 1284.874 | 2.2 | 1.51633 / 64.1 | element 9 |
| 18 | -26.693 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.507 | mm | 0.098 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 36.624 | mm | 0.03 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 39.259 | mm | 0.03 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 34.2 | mm | 0.137 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 43.937 | mm | 0.03 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
