# Endoscope objective, 10 elements, 1 to 0.999 mm, f/3.755 to 3.76

- lens: US9459443B2/example-1
- source: US9459443B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 0.999
- f_number: 3.755 to 3.76
- half_field_deg: 79.65 to 75.35
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscopic objective optical system and imaging
apparatus". It has 10 elements with spherical surfaces only. The focal length is 1 to 0.999 mm at
f/3.755 to 3.76, with a half field of 79.65 to 75.35 degrees. Two cemented elements move for
focusing on near objects.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d8 | d11 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.755 | 79.65 | 20.4 | 0.48991 | 3.25356 |
| 2 | 0.999 | 3.76 | 75.35 | 4.9 | 1.03205 | 2.71142 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6321 | 1.883 / 40.76 |  |
| 2 | 1.8812 | 0.6957 | air |  |
| 3 | infinity | 0.0158 | air | field stop or flare stop |
| 4 | infinity | 0.9482 | 1.521 / 65.12 | plane plate |
| 5 | infinity | 0.3161 | air |  |
| 6 | -5.3755 | 0.4741 | 1.883 / 40.76 |  |
| 7 | 3.2188 | 0.7902 | 1.58144 / 40.75 |  |
| 8 | -32.1823 | d8 | air |  |
| 9 | 3.9802 | 1.1062 | 1.58267 / 46.42 |  |
| 10 | -2.0251 | 0.6321 | 1.816 / 46.62 |  |
| 11 | -54.4755 | d11 | air |  |
| 12 | infinity | 0.158 | air | stop |
| 13 | 11.0632 | 0.4741 | 1.883 / 40.76 |  |
| 14 | 1.7988 | 0.9482 | 1.80518 / 25.42 |  |
| 15 | 6.186 | 0.079 | air |  |
| 16 | 2.7854 | 1.2643 | 1.58144 / 40.75 |  |
| 17 | -4.4702 | 0.1264 | air |  |
| 18 | 3.3806 | 1.2643 | 1.51823 / 58.90 |  |
| 19 | -1.8964 | 0.4741 | 1.92286 / 18.90 |  |
| 20 | -20.5234 | 0.7428 | air |  |
| 21 | infinity | 0.0474 | air | field stop or flare stop |
| 22 | infinity | 0.0522 | 1.53 / 56.00 | plane plate |
| 23 | infinity | 5.7019 | 1.72916 / 54.68 | plane plate |
| 24 | infinity | 0.0158 | 1.51 / 64.00 | plane plate |
| 25 | infinity | 0.7902 | 1.6135 / 50.49 | plane plate |
| 26 | infinity | 0.3161 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 0.999 | mm | 0.004 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 0.989 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
