# Zoom lens, 13 elements, 5.97 to 56.3 mm, f/1.2 to 1.6

- lens: US5282089A/example-3
- source: US5282089A
- example: Example 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.97 to 56.3
- f_number: 1.2 to 1.6
- half_field_deg: 26.6 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 13 elements with
spherical surfaces only. The focal length is 5.97 to 56.3 mm at f/1.2 to 1.6, with a half field of
26.6 to 2.9 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 1.2 | 26.6 | 1.04 | 19.91 | 6.41 | 4.9 |
| 2 | 56.3 | 1.6 | 2.9 | 21.42 | 5.15 | 0.8 | 4.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.714 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 31.885 | 8.33 | 1.62299 / 58.1 | element 2 |
| 3 | -561.306 | 0.1 | air |  |
| 4 | 27.06 | 4.71 | 1.713 / 53.8 | element 3 |
| 5 | 70.565 | d5 | air |  |
| 6 | 56.91 | 1.2 | 1.804 / 46.6 | element 4 |
| 7 | 7.862 | 4.14 | air |  |
| 8 | -19.904 | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 56.474 | 0.1 | air |  |
| 10 | 19.708 | 1.85 | 1.84666 / 23.9 | element 6 |
| 11 | 147.316 | d11 | air |  |
| 12 | -22.49 | 1.2 | 1.6968 / 55.5 | element 7 |
| 13 | -8188.535 | d13 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 | filter or cover plate |
| 15 | infinity | 3.8 | air |  |
| 16 | 57.932 | 4.7 | 1.6968 / 55.5 | element 8 |
| 17 | -19.997 | 0.1 | air |  |
| 18 | 25.08 | 4.01 | 1.53172 / 48.9 | element 9 |
| 19 | -34.292 | 0.96 | air |  |
| 20 | -19.041 | 1.2 | 1.84666 / 23.9 | element 10 |
| 21 | 512.251 | 0.1 | air |  |
| 22 | 11.544 | 4.01 | 1.48749 / 70.2 | element 11 |
| 23 | 34.25 | 6.13 | air |  |
| 24 | 12.509 | 1.2 | 1.6968 / 55.5 | element 12 |
| 25 | 6.594 | 1.4 | air |  |
| 26 | 10.893 | 3.1 | 1.48749 / 70.2 | element 13 |
| 27 | -22.129 | 1 | air |  |
| 28 | infinity | 4.7 | 1.49782 / 66.8 | filter or cover plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.9 | mm | 0.03582 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 56.3 | mm | 0.225 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 4.9 | mm | 0.3378 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
