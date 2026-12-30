# Zoom lens, 9 elements, 28.803 to 49 mm, f/3.5 to 4.5

- lens: US4142779A/example-1
- source: US4142779A
- example: Example 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.803 to 49
- f_number: 3.5 to 4.5
- half_field_deg: 38 to 24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 9
elements with spherical surfaces only. The focal length is 28.803 to 49 mm at f/3.5 to 4.5, with a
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

| position | focal length | F-number | half field (deg) | d8 | d18 |
|---|---|---|---|---|---|
| 1 | 28.803 | 3.5 | 38 | 27.6 | 41.217 |
| 2 | 40 | 4 | not given | 11.9169 | 49.812 |
| 3 | 49 | 4.5 | 24 | 4.5074 | 56.72 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.224 | 3.5 | 1.58913 / 61.1 | element 1 |
| 2 | -3721.425 | 0.1 | air |  |
| 3 | 105.692 | 1.7 | 1.8061 / 40.9 | element 2 |
| 4 | 19.089 | 6.77 | air |  |
| 5 | -260.395 | 1.5 | 1.64 / 60.2 | element 3 |
| 6 | 64.303 | 2.53 | air |  |
| 7 | 32.315 | 3.18 | 1.80518 / 25.4 | element 4 |
| 8 | 85.92 | d8 | air |  |
| 9 | 69.229 | 1.94 | 1.755 / 52.4 | element 5 |
| 10 | -95.618 | 0.1 | air |  |
| 11 | 20.592 | 2 | 1.755 / 52.4 | element 6 |
| 12 | 44.108 | 6.17 | air |  |
| 13 | -67.806 | 3.77 | 1.80518 / 25.4 | element 7 |
| 14 | 22.366 | 2.24 | air |  |
| 15 | 104.399 | 3 | 1.56013 / 47 | element 8 |
| 16 | -27.764 | 0.1 | air |  |
| 17 | -482.24 | 2 | 1.51633 / 64.1 | element 9 |
| 18 | -50.921 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.803 | mm | 0.115 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 41.217 | mm | 0.03 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 49.812 | mm | 0.03 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 56.72 | mm | 0.03 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
