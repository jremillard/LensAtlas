# Zoom lens, 10 elements, 39 to 107 mm, f/4.4 to 8

- lens: US5493447A/embodiment-6
- source: US5493447A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 107
- f_number: 4.4 to 8
- half_field_deg: 29.6 to 11.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Small-sized zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 39 to 107 mm at f/4.4 to 8, with a half field of 29.6
to 11.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d6 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 39 | 4.4 | 29.6 | 2.8416 | 5.3485 | 13.555 | 9.9222 |
| 2 | 70 | 6 | 16.8 | 12.8848 | 2.7058 | 6.1545 | 27.536 |
| 3 | 107 | 8 | 11.2 | 19.3321 | 1.0051 | 1.4079 | 46.8552 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.5562 | 1.3 | 1.80518 / 25.35 | element 1 |
| 2 | 18.1629 | 3 | 1.62041 / 60.14 | element 2 |
| 3 | 79.5064 | d3 | air |  |
| 4 | -22.1277 | 1 | 1.77279 / 49.45 | element 3 |
| 5 | 12.4827 | 2.5 | 1.75692 / 31.62 | element 4 |
| 6 | 10327.071 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 84.0662 | 2 | 1.58913 / 61.09 | element 5 |
| 9 | -33.9478 | 0.1 | air |  |
| 10 | 48.8731 | 3 | 1.5186 / 69.98 | element 6 |
| 11 | -11.3722 | 1 | 1.78472 / 25.8 | element 7 |
| 12 | -19.5932 | d12 | air |  |
| 13 | -40.2371 | 2.6 | 1.78472 / 25.8 | element 8 |
| 14 | -19.7127 | 1.3 | air |  |
| 15 | -28.3502 | 1.3 | 1.713 / 53.93 | element 9 |
| 16 | -115.0414 | 4 | air |  |
| 17 | -14.6652 | 1.2 | 1.713 / 53.93 | element 10 |
| 18 | -92.2345 | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.9222 | mm | 0.234 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.536 | mm | 0.42 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 107 | mm | 0.428 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 46.8552 | mm | 0.642 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the index of surface 4 is 1.77279, the patent
  text has 1.78797. The Abbe number of 49.45 belongs to the glass with 1.77279. With this number the
  printed focal lengths and back focuses follow at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
