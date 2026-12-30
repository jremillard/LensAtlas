# Zoom lens, 13 elements, 13 to 65 mm, f/2

- lens: US5889619A/embodiment-4
- source: US5889619A
- example: Fourth Embodiment in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13 to 65
- f_number: 2
- half_field_deg: 23.5 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 13 to 65 mm at f/2, with a half field of
23.5 to 4.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 13 | 2 | 23.5 | 1.45 | 58.12 | 2 | 0 |
| 2 | 30 | 2 | 10.3 | 33.49 | 19.66 | 8.42 | 0 |
| 3 | 65 | 2 | 4.8 | 51.92 | 7.45 | 2.21 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.158 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 74.166 | 10.65 | 1.62041 / 60.3 | element 2 |
| 3 | -2128.924 | 0.15 | air |  |
| 4 | 74.515 | 7.22 | 1.7725 / 49.6 | element 3 |
| 5 | 232.291 | d5 | air |  |
| 6 | 129.555 | 1.8 | 1.804 / 46.6 | element 4 |
| 7 | 18.82 | 8.58 | air |  |
| 8 | -72.695 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | 60.596 | 0.77 | air |  |
| 10 | 36.112 | 7 | 1.84666 / 23.9 | element 6 |
| 11 | 1176.891 | d11 | air |  |
| 12 | -32.277 | 1.8 | 1.60311 / 60.7 | element 7 |
| 13 | -71.012 | d13 | air |  |
| 14 | infinity | 1.85 | air | stop |
| 15 | 84.665 | 4.01 | 1.84666 / 23.8 | element 8 |
| 16 | -47.999 | 0.68 | air |  |
| 17 | -33.976 | 1.8 | 1.8044 / 39.6 | element 9 |
| 18 | 36.37 | 1.14 | air |  |
| 19 | 103.966 | 5.08 | 1.62041 / 60.3 | element 10 |
| 20 | -49.834 | 17.87 | air |  |
| 21 | 56.361 | 7.29 | 1.48749 / 70.2 | element 11 |
| 22 | -39.626 | 0.1 | air |  |
| 23 | 56.308 | 2 | 1.84666 / 23.8 | element 12 |
| 24 | 23.872 | 2.87 | air |  |
| 25 | 28.101 | 6.53 | 1.62041 / 60.3 | element 13 |
| 26 | -94.625 | 18.5 | air |  |
| 27 | infinity | 46.2 | 1.51633 / 64.1 | cover plate |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.052 | printed | Fourth Embodiment in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | Fourth Embodiment in text.md |
| f_3 | focal length | position 3 | 65 | mm | 0.26 | printed | Fourth Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | Fourth Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | Fourth Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | Fourth Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 14 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
