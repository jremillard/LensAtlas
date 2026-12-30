# Zoom lens, 9 elements, 26 to 31 mm, f/2.8

- lens: US4185893A/example-ii
- source: US4185893A
- example: EXAMPLE II in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 26 to 31
- f_number: 2.8
- half_field_deg: 40.3 to 35.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lenses". It has 9 elements
with spherical surfaces only. The focal length is 26 to 31 mm at f/2.8, with a half field of 40.3 to
35.3 degrees. The table gives 2 positions.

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
| 1 | 26 | 2.8 | 40.3 | 6.4 | 36.784 |
| 2 | 31 | 2.8 | 35.3 | 1.5341 | 41.491 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.728 | 3.4 | 1.56873 / 63.1 | element 1 |
| 2 | -2811.257 | 0.1 | air |  |
| 3 | 65.898 | 1.5 | 1.804 / 46.6 | element 2 |
| 4 | 15.89 | 5.18 | air |  |
| 5 | 73.486 | 1.4 | 1.804 / 46.6 | element 3 |
| 6 | 27.49 | 6.84 | air |  |
| 7 | 25.726 | 2.4 | 1.80518 / 25.4 | element 4 |
| 8 | 40.61 | d8 | air |  |
| 9 | 38.361 | 8.55 | 1.72342 / 38 | element 5 |
| 10 | -77.574 | 2 | air |  |
| 11 | 22.047 | 2.86 | 1.804 / 46.6 | element 6 |
| 12 | 109.428 | 1.53 | air |  |
| 13 | -48.177 | 5.53 | 1.84666 / 23.9 | element 7 |
| 14 | 20.603 | 1.94 | air |  |
| 15 | -193.273 | 2.41 | 1.64 / 60.1 | element 8 |
| 16 | -23.453 | 0.1 | air |  |
| 17 | -5771.737 | 2.1 | 1.51821 / 65 | element 9 |
| 18 | -33.615 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26 | mm | 0.104 | printed | EXAMPLE II in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 36.784 | mm | 0.16 | printed | EXAMPLE II in text.md |
| f_2 | focal length | position 2 | 31 | mm | 0.124 | printed | EXAMPLE II in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 41.491 | mm | 0.16 | printed | EXAMPLE II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
