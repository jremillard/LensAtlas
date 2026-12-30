# Zoom lens, 14 elements, 6.18 to 87.5 mm, f/1.2 to 1.8

- lens: US5786943A/embodiment-1
- source: US5786943A
- example: First Embodiment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 87.5
- f_number: 1.2 to 1.8
- half_field_deg: 27 to 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system having a high
zoom ratio". It has 14 elements with spherical surfaces only. The focal length is 6.18 to 87.5 mm at
f/1.2 to 1.8, with a half field of 27 to 1.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 1.2 | 27 | 0.83 | 43.27 | 3.72 | 0 |
| 2 | 30 | 1.2 | 5.5 | 32.01 | 5.94 | 9.86 | 0 |
| 3 | 87.5 | 1.8 | 1.9 | 41.36 | 5.68 | 0.78 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.547 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 52.445 | 10.7 | 1.62041 / 60.3 | element 2 |
| 3 | -176.3 | 0.1 | air |  |
| 4 | 43.58 | 5.2 | 1.6968 / 55.5 | element 3 |
| 5 | 95.9 | d5 | air |  |
| 6 | 48.884 | 1.2 | 1.804 / 46.6 | element 4 |
| 7 | 14.266 | 5.88 | air |  |
| 8 | -18.093 | 1.2 | 1.6968 / 55.5 | element 5 |
| 9 | 18.093 | 3 | 1.84666 / 23.8 | element 6 |
| 10 | 330 | d10 | air |  |
| 11 | -25.97 | 1.2 | 1.6968 / 55.5 | element 7 |
| 12 | -166.077 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.1 | cover plate |
| 14 | infinity | 1 | air |  |
| 15 | infinity | 2.8 | air | stop |
| 16 | 83.62 | 5.4 | 1.72916 / 54.7 | element 8 |
| 17 | -27.09 | 0.1 | air |  |
| 18 | 33.696 | 3.7 | 1.62041 / 60.3 | element 9 |
| 19 | -115.546 | 2.42 | air |  |
| 20 | -24.9 | 1.2 | 1.84666 / 23.8 | element 10 |
| 21 | -196.875 | 0.1 | air |  |
| 22 | 22.78 | 3.6 | 1.58913 / 61.2 | element 11 |
| 23 | 84.318 | 9.18 | air |  |
| 24 | 45.2 | 2.8 | 1.62041 / 60.3 | element 12 |
| 25 | -60.5 | 0.1 | air |  |
| 26 | 19.823 | 1.2 | 1.834 / 37.2 | element 13 |
| 27 | 9.066 | 1.43 | air |  |
| 28 | 14 | 3 | 1.56384 / 60.7 | element 14 |
| 29 | -123.305 | 9.68 | air |  |
| 30 | infinity | 3.5 | 1.49782 / 66.8 | cover plate |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | First Embodiment in text.md |
| f_3 | focal length | position 3 | 87.5 | mm | 0.35 | printed | First Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | First Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | First Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 15 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
