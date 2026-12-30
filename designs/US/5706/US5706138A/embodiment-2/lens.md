# Zoom lens, 14 elements, 8.24 to 116.5 mm, f/1.7 to 2.4

- lens: US5706138A/embodiment-2
- source: US5706138A
- example: Second Embodiment in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.24 to 116.5
- f_number: 1.7 to 2.4
- half_field_deg: 26.8 to 1.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system having a high
zoom ratio". It has 14 elements with spherical surfaces only. The focal length is 8.24 to 116.5 mm
at f/1.7 to 2.4, with a half field of 26.8 to 1.9 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 8.24 | 1.7 | 26.8 | 0.92 | 40.11 | 4.44 | 0 |
| 2 | 40 | 1.7 | 5.5 | 30.26 | 5.08 | 10.13 | 0 |
| 3 | 116.5 | 2.4 | 1.9 | 38.86 | 5.8 | 0.82 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.903 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 47.034 | 10.8 | 1.62041 / 60.3 | element 2 |
| 3 | -348.942 | 0.1 | air |  |
| 4 | 44.732 | 5.8 | 1.71299 / 53.9 | element 3 |
| 5 | 146.536 | d5 | air |  |
| 6 | 77.586 | 1.3 | 1.804 / 46.6 | element 4 |
| 7 | 13.25 | 5.7 | air |  |
| 8 | -17.75 | 1.4 | 1.6968 / 55.5 | element 5 |
| 9 | 17.75 | 3.2 | 1.84666 / 23.8 | element 6 |
| 10 | -218.7 | d10 | air |  |
| 11 | -27.17 | 1.4 | 1.6968 / 55.5 | element 7 |
| 12 | -249.207 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.1 | cover plate |
| 14 | infinity | 1 | air |  |
| 15 | infinity | 2.8 | air | stop |
| 16 | -401.207 | 3.73 | 1.6228 / 57 | element 8 |
| 17 | -31.447 | 0.1 | air |  |
| 18 | 73.718 | 4.2 | 1.56384 / 60.7 | element 9 |
| 19 | -59.425 | 0.43 | air |  |
| 20 | 41.057 | 7 | 1.48749 / 70.2 | element 10 |
| 21 | -29.107 | 1.6 | 1.78472 / 25.7 | element 11 |
| 22 | -170.68 | 27.62 | air |  |
| 23 | 44.369 | 2.2 | 1.51633 / 64.1 | element 12 |
| 24 | -318.66 | 0.1 | air |  |
| 25 | 33.558 | 1.2 | 1.83481 / 42.7 | element 13 |
| 26 | 11.169 | 1.01 | air |  |
| 27 | 12.758 | 4 | 1.51633 / 64.1 | element 14 |
| 28 | -27.711 | 11.83 | air |  |
| 29 | infinity | 3.5 | 1.49782 / 66.8 | cover plate |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.24 | mm | 0.033 | printed | Second Embodiment in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Second Embodiment in text.md |
| f_3 | focal length | position 3 | 116.5 | mm | 0.466 | printed | Second Embodiment in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0 | mm | 0.05 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop has a row of its own here. Surfaces after row 15 have a number one higher than in the
  patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
