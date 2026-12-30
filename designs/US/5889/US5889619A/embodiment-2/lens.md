# Zoom lens, 14 elements, 12.88 to 63 mm, f/2

- lens: US5889619A/embodiment-2
- source: US5889619A
- example: Second Embodiment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.88 to 63
- f_number: 2
- half_field_deg: 23.7 to 5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 12.88 to 63 mm at f/2, with a half field
of 23.7 to 5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 12.88 | 2 | 23.7 | 1.65 | 48.38 | 2.51 | 0 |
| 2 | 30 | 2 | 10.5 | 28.51 | 18.87 | 5.15 | 0 |
| 3 | 63 | 2 | 5 | 44.04 | 3.65 | 4.84 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113 | 2.9 | 1.834 / 37.2 | element 1 |
| 2 | 51.7 | 16.55 | 1.48749 / 70.2 | element 2 |
| 3 | -511.003 | 0.15 | air |  |
| 4 | 49.229 | 14.1 | 1.497 / 81.6 | element 3 |
| 5 | 600 | d5 | air |  |
| 6 | 129.576 | 1.7 | 1.816 / 46.6 | element 4 |
| 7 | 16 | 7.51 | air |  |
| 8 | -57.456 | 1.5 | 1.618 / 63.4 | element 5 |
| 9 | 39.113 | 0.1 | air |  |
| 10 | 27.915 | 5.3 | 1.80518 / 25.4 | element 6 |
| 11 | 171.423 | d11 | air |  |
| 12 | -22.703 | 1.5 | 1.6968 / 55.5 | element 7 |
| 13 | 68.381 | 3.55 | 1.66998 / 39.3 | element 8 |
| 14 | -120.6 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 71.903 | 4.6 | 1.84666 / 23.8 | element 9 |
| 17 | -40.836 | 6.93 | air |  |
| 18 | -23.707 | 1.8 | 1.834 / 37.2 | element 10 |
| 19 | 35.349 | 6.65 | 1.618 / 63.4 | element 11 |
| 20 | -35.349 | 2.9 | air |  |
| 21 | 40.768 | 7.15 | 1.497 / 81.6 | element 12 |
| 22 | -40.768 | 0.1 | air |  |
| 23 | 36 | 2 | 1.84666 / 23.8 | element 13 |
| 24 | 18.86 | 3.86 | air |  |
| 25 | 23.205 | 6.7 | 1.60311 / 60.7 | element 14 |
| 26 | -254.587 | 17.96 | air |  |
| 27 | infinity | 30 | 1.60342 / 38 | cover plate |
| 28 | infinity | 16.2 | 1.51633 / 64.1 | cover plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.88 | mm | 0.0515 | printed | Second Embodiment in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | Second Embodiment in text.md |
| f_3 | focal length | position 3 | 63 | mm | 0.252 | printed | Second Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 15 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
