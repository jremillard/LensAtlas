# Zoom lens for near objects at a fixed distance, 17 elements, 14.85 to 84.6 mm, f/2 to 3.3

- lens: US5978150A/embodiment-12
- source: US5978150A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 14.85 to 84.6
- f_number: 2 to 3.3
- half_field_deg: 20.23 to 3.91
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for an object at a fixed distance of about 0.7 m, with a constant distance from
the object to the image. Five groups of positive, negative, positive, negative and positive power. A
flat filter stands in front. 17 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | magnification | F-number | half field (deg) | d7 | d14 | d19 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.85 | 692.544 | -0.02 | 2 | 20.23 | 0.184 | 47.862 | 0.965 | 11.721 | 38.789 |
| 2 | not given | 692.544 | -0.025 | not given | not given | 3.579 | 42.357 | 3.621 | 11.157 | 38.789 |
| 3 | not given | 692.544 | -0.04 | not given | not given | 9.671 | 31.474 | 9.729 | 9.858 | 38.789 |
| 4 | not given | 692.544 | -0.05 | not given | not given | 12.098 | 26.549 | 12.901 | 9.184 | 38.789 |
| 5 | not given | 692.544 | -0.08 | not given | not given | 16.413 | 16.449 | 20.249 | 7.621 | 38.789 |
| 6 | 84.6 | 692.544 | -0.1 | 3.3 | 3.91 | 18.31 | 11.323 | 23.955 | 7.145 | 38.789 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.51680 / 64.1 | filter |
| 2 | infinity | 2 | air |  |
| 3 | 90.091 | 1.5 | 1.80518 / 25.3 | element 1 |
| 4 | 37 | 6.8 | 1.69350 / 53.7 | element 2 |
| 5 | 546.28 | 0.2 | air |  |
| 6 | 34.551 | 5 | 1.67025 / 57.5 | element 3 |
| 7 | 92.696 | d7 | air |  |
| 8 | 42.215 | 1.2 | 1.74810 / 52.3 | element 4 |
| 9 | 17.151 | 6 | air |  |
| 10 | -84.179 | 1.1 | 1.74810 / 52.3 | element 5 |
| 11 | 39.416 | 0.2 | air |  |
| 12 | 31.834 | 5 | 1.80518 / 25.3 | element 6 |
| 13 | -60 | 1 | 1.77279 / 49.5 | element 7 |
| 14 | 39.749 | d14 | air |  |
| 15 | 54.499 | 2.7 | 1.49782 / 82.5 | element 8 |
| 16 | -26.574 | 1 | 1.80518 / 25.3 | element 9 |
| 17 | -42.259 | 0.2 | air |  |
| 18 | 32.989 | 2.6 | 1.49782 / 82.5 | element 10 |
| 19 | 420.82 | d19 | air |  |
| 20 | -145.228 | 2.4 | 1.80518 / 25.3 | element 11 |
| 21 | -18.5 | 1 | 1.62280 / 57.0 | element 12 |
| 22 | 55.24 | 3 | air |  |
| 23 | -21.09 | 1 | 1.74400 / 45.0 | element 13 |
| 24 | 182.353 | d24 | air |  |
| 25 | -123.047 | 5.5 | 1.49782 / 82.5 | element 14 |
| 26 | -13.3 | 1 | 1.80518 / 25.3 | element 15 |
| 27 | -20.301 | 0.2 | air |  |
| 28 | 107.341 | 3.5 | 1.49782 / 82.5 | element 16 |
| 29 | -47.37 | 0.2 | air |  |
| 30 | 38.216 | 3.5 | 1.49782 / 82.5 | element 17 |
| 31 | -4596.038 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.85 | mm | 0.0594 | printed | Table 12 in text.md |
| f_6 | focal length | position 6 | 84.6 | mm | 0.3384 | printed | Table 12 in text.md |
| bf_1 | back focal distance | position 1 | 38.789 | mm | 0.078 | printed | Table 12 in text.md |
| bf_2 | back focal distance | position 2 | 38.789 | mm | 0.078 | printed | Table 12 in text.md |
| bf_3 | back focal distance | position 3 | 38.789 | mm | 0.078 | printed | Table 12 in text.md |
| bf_4 | back focal distance | position 4 | 38.789 | mm | 0.078 | printed | Table 12 in text.md |
| bf_5 | back focal distance | position 5 | 38.789 | mm | 0.078 | printed | Table 12 in text.md |
| bf_6 | back focal distance | position 6 | 38.789 | mm | 0.078 | printed | Table 12 in text.md |
| magnification_1 | magnification | position 1 | -0.02 | 1 | 8e-05 | printed | Table 12 in text.md |
| magnification_2 | magnification | position 2 | -0.025 | 1 | 0.0001 | printed | Table 12 in text.md |
| magnification_3 | magnification | position 3 | -0.04 | 1 | 0.00016 | printed | Table 12 in text.md |
| magnification_4 | magnification | position 4 | -0.05 | 1 | 0.0002 | printed | Table 12 in text.md |
| magnification_5 | magnification | position 5 | -0.08 | 1 | 0.00032 | printed | Table 12 in text.md |
| magnification_6 | magnification | position 6 | -0.1 | 1 | 0.0004 | printed | Table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 5.500 for the thickness behind surface 6. It is 5.000, and the index of element
  7 is 1.77279 instead of the printed 1.7279: with them the printed focal lengths of the first two
  groups (58.837 and -19.3) follow exactly.
- The image lies 0.036 mm nearer than printed at all positions. One number of the last group may
  have a small misprint (its focal length is 24.197 instead of 24.21).
- The printed focal lengths of the five groups and the printed magnifications prove the table: all
  follow to about four digits.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
