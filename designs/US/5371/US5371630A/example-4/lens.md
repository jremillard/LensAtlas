# Zoom lens, 13 elements, 5 to 60.2 mm, f/1.2 to 1.6

- lens: US5371630A/example-4
- source: US5371630A
- example: Example 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 60.2
- f_number: 1.2 to 1.6
- half_field_deg: 29.9 to 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kabushiki Kaisha from the patent "Zoom lens system". It has 13 elements
with spherical surfaces only. The focal length is 5 to 60.2 mm at f/1.2 to 1.6, with a half field of
29.9 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 5 | 1.2 | 29.9 | 0.8 | 25.6 | 1.17 | 4.05 |
| 2 | 23 | 1.4 | 7.3 | 18.44 | 4.26 | 4.87 | 4.05 |
| 3 | 60.2 | 1.6 | 2.8 | 23.39 | 3.19 | 0.99 | 4.05 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.986 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 27.127 | 6.83 | 1.60311 / 60.7 | element 2 |
| 3 | 765.866 | 0.1 | air |  |
| 4 | 25.85 | 4.81 | 1.6968 / 55.5 | element 3 |
| 5 | 67.734 | d5 | air |  |
| 6 | 30.071 | 1 | 1.804 / 46.6 | element 4 |
| 7 | 6.429 | 4.3 | air |  |
| 8 | -25.071 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 18.029 | 0.1 | air |  |
| 10 | 12.833 | 3.86 | 1.84666 / 23.8 | element 6 |
| 11 | 41.059 | d11 | air |  |
| 12 | -22.846 | 1 | 1.629 / 53.8 | element 7 |
| 13 | 94.284 | d13 | air |  |
| 14 | -106.893 | 3.35 | 1.7725 / 49.6 | element 8 |
| 15 | -14.818 | 0.1 | air |  |
| 16 | 22.964 | 2.73 | 1.7725 / 49.6 | element 9 |
| 17 | -60.808 | 1.22 | air |  |
| 18 | -24.397 | 1 | 1.84666 / 23.8 | element 10 |
| 19 | -80.177 | 1.2 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 | filter or cover plate |
| 21 | infinity | 11.85 | air |  |
| 22 | 10.065 | 2.5 | 1.49 / 69.8 | element 11 |
| 23 | -75.67 | 0.1 | air |  |
| 24 | 23.028 | 0.8 | 1.84666 / 23.8 | element 12 |
| 25 | 7.307 | 1 | air |  |
| 26 | 13.944 | 1.55 | 1.7725 / 49.6 | element 13 |
| 27 | -70.581 | 1.9 | air |  |
| 28 | infinity | 4.7 | 1.51633 / 64.1 | filter or cover plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.02 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.05 | mm | 0.03 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 23 | mm | 0.092 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 4.05 | mm | 0.138 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 60.2 | mm | 0.241 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 4.05 | mm | 0.3612 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the two parts of the fourth lens group, where the flat plate
  stands.
- Misprint corrected: the shortest focal length is 5.00 mm, the patent text has 5.50. The lens table
  gives 5.00 with the printed back focus, and the half field of 29.9 degrees fits only this value.
- The table was read by an AI from the text of the patent and traced before it was taken.
