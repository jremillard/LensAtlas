# Endoscope objective, 8 elements, 1 to 0.99 mm, f/3.739 to 3.736

- lens: US9459443B2/example-4
- source: US9459443B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 0.99
- f_number: 3.739 to 3.736
- half_field_deg: 66.65 to 68.15
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscopic objective optical system and imaging
apparatus". It has 8 elements with spherical surfaces only. The focal length is 1 to 0.99 mm at
f/3.739 to 3.736, with a half field of 66.65 to 68.15 degrees. Two cemented elements move for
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

| position | focal length | F-number | half field (deg) | object distance | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 1 | 3.739 | 66.65 | 19.2 | 1.96471 | 0.2825 |
| 2 | 0.99 | 3.736 | 68.15 | 4.6 | 0.63955 | 1.60767 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5967 | 1.883 / 40.76 |  |
| 2 | 1.7036 | 0.7062 | air |  |
| 3 | infinity | 0.0448 | air | field stop or flare stop |
| 4 | infinity | 0.8951 | 1.518 / 75.00 | plane plate |
| 5 | infinity | 0.2796 | air |  |
| 6 | -4.0284 | 0.4485 | 1.883 / 40.76 |  |
| 7 | 8.3388 | 0.1466 | air |  |
| 8 | 3.5894 | 1.1194 | 1.92286 / 18.90 |  |
| 9 | -15.8261 | d9 | air |  |
| 10 | -1.5081 | 0.7401 | 1.77529 / 51.13 |  |
| 11 | -2.0343 | d11 | air |  |
| 12 | infinity | 0.0448 | air | stop |
| 13 | 7.3029 | 0.9108 | 1.50217 / 57.99 |  |
| 14 | -1.815 | 0.3729 | 1.95857 / 32.95 |  |
| 15 | -2.9271 | 0.0298 | air |  |
| 16 | infinity | 0.0448 | air | field stop or flare stop |
| 17 | 9.1509 | 0.9811 | 1.5289 / 45.11 |  |
| 18 | -1.8128 | 0.4475 | 1.92286 / 18.90 |  |
| 19 | -2.8699 | 0.7099 | air |  |
| 20 | infinity | 0.0448 | air | field stop or flare stop |
| 21 | infinity | 0.0492 | 1.53 / 56.00 | plane plate |
| 22 | infinity | 5.3823 | 1.72916 / 54.68 | plane plate |
| 23 | infinity | 0.0149 | 1.51 / 64.00 | plane plate |
| 24 | infinity | 0.7459 | 1.61062 / 50.49 | plane plate |
| 25 | infinity | 0.2984 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 0.99 | mm | 0.00396 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 0.934 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
