# Zoom lens, 14 elements, 13 to 65 mm, f/2

- lens: US5889619A/embodiment-3
- source: US5889619A
- example: Third Embodiment in text.md
- type: zoom lens
- elements: 14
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

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 13 to 65 mm at f/2, with a half field of
23.5 to 4.8 degrees. The table gives 3 positions.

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
| 1 | 13 | 2 | 23.5 | 1.6 | 58.38 | 2.5 | 0 |
| 2 | 30 | 2 | 10.3 | 35.61 | 18.85 | 8.02 | 0 |
| 3 | 65 | 2 | 4.8 | 55.92 | 2.47 | 4.09 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.585 | 2.2 | 1.834 / 37.2 | element 1 |
| 2 | 61.583 | 13.66 | 1.48749 / 70.2 | element 2 |
| 3 | -408.267 | 0.15 | air |  |
| 4 | 60.607 | 11.45 | 1.48749 / 70.2 | element 3 |
| 5 | 2282.659 | d5 | air |  |
| 6 | 197.641 | 1.8 | 1.804 / 46.6 | element 4 |
| 7 | 19.836 | 7.96 | air |  |
| 8 | -101.851 | 1.5 | 1.7725 / 49.6 | element 5 |
| 9 | 67.48 | 0.69 | air |  |
| 10 | 35.651 | 5 | 1.84666 / 23.9 | element 6 |
| 11 | 227.982 | d11 | air |  |
| 12 | -31.62 | 1.5 | 1.60311 / 60.7 | element 7 |
| 13 | infinity | 2.6 | 1.74077 / 27.8 | element 8 |
| 14 | -117.975 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 52.73 | 3.35 | 1.84666 / 23.8 | element 9 |
| 17 | -89.526 | 1.89 | air |  |
| 18 | -35.695 | 1.8 | 1.8044 / 39.6 | element 10 |
| 19 | 29.266 | 2.3 | air |  |
| 20 | 66.093 | 4.38 | 1.60311 / 60.7 | element 11 |
| 21 | -61.571 | 10.07 | air |  |
| 22 | 64.175 | 7.8 | 1.497 / 81.6 | element 12 |
| 23 | -31.02 | 0.1 | air |  |
| 24 | 45.221 | 2 | 1.84666 / 23.8 | element 13 |
| 25 | 22.175 | 2.02 | air |  |
| 26 | 25.242 | 6.89 | 1.62041 / 60.3 | element 14 |
| 27 | -145.689 | 18.43 | air |  |
| 28 | infinity | 46.2 | 1.51633 / 64.1 | cover plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13 | mm | 0.052 | printed | Third Embodiment in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | Third Embodiment in text.md |
| f_3 | focal length | position 3 | 65 | mm | 0.26 | printed | Third Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | Third Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | Third Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | Third Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 15 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
