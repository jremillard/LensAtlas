# Zoom lens, 10 elements, 28.781 to 49 mm, f/3.5 to 4.5

- lens: US4142779A/example-2
- source: US4142779A
- example: Example 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.781 to 49
- f_number: 3.5 to 4.5
- half_field_deg: 38 to 24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 28.781 to 49 mm at f/3.5 to 4.5, with a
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
| 1 | 28.781 | 3.5 | 38 | 27.37 | 40.482 |
| 2 | 40 | 4 | not given | 11.797 | 49.083 |
| 3 | 49 | 4.5 | 24 | 4.46 | 55.984 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.072 | 3.5 | 1.58913 / 61.1 | element 1 |
| 2 | -3054.716 | 0.1 | air |  |
| 3 | 107.95 | 1.7 | 1.8061 / 40.9 | element 2 |
| 4 | 19.03 | 6.76 | air |  |
| 5 | -230.929 | 1.5 | 1.64 / 60.2 | element 3 |
| 6 | 65.867 | 2.79 | air |  |
| 7 | 32.889 | 3.18 | 1.80518 / 25.4 | element 4 |
| 8 | 88.2 | d8 | air |  |
| 9 | 77.394 | 1.94 | 1.7725 / 49.7 | element 5 |
| 10 | -105.52 | 0.1 | air |  |
| 11 | 21.38 | 2 | 1.7725 / 49.7 | element 6 |
| 12 | 40.674 | 3.37 | air |  |
| 13 | 37.468 | 2 | 1.51633 / 64.1 | element 7 |
| 14 | 87.373 | 1.65 | air |  |
| 15 | -69.12 | 3.54 | 1.80518 / 25.4 | element 8 |
| 16 | 21.58 | 2.44 | air |  |
| 17 | 251.725 | 3 | 1.56013 / 47 | element 9 |
| 18 | -26.946 | 0.1 | air |  |
| 19 | -418.582 | 2 | 1.51633 / 64.1 | element 10 |
| 20 | -54 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.781 | mm | 0.115 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.482 | mm | 0.03 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 49.083 | mm | 0.03 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 55.984 | mm | 0.03 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
