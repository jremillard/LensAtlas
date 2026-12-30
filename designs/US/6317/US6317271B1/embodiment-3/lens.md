# Zoom lens, 13 elements, 46 to 88 mm, f/2.8

- lens: US6317271B1/embodiment-3
- source: US6317271B1
- example: Table 3, Embodiment 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46 to 88
- f_number: 2.8
- half_field_deg: 25.9 to 13.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 46 to 88 mm at f/2.8, with a half field
of 25.9 to 13.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 46 | 2.8 | 25.9 | 38.616 | 7.765 | 13.715 | 45.86 |
| 2 | 63 | 2.8 | 19 | 16.481 | 13.068 | 8.413 | 51.16 |
| 3 | 88 | 2.8 | 13.6 | 1.2 | 20.181 | 1.3 | 58.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 153.59 | 1.5 | 1.6968 / 55.5 | element 1 |
| 2 | 42.838 | 7.552 | air |  |
| 3 | -185.636 | 1.5 | 1.618 / 63.4 | element 2 |
| 4 | 87.994 | 0.2 | air |  |
| 5 | 62.927 | 4.716 | 1.80518 / 25.4 | element 3 |
| 6 | 208.882 | d6 | air |  |
| 7 | 92.567 | 5.512 | 1.618 / 63.4 | element 4 |
| 8 | -92.567 | 0.15 | air |  |
| 9 | 44.324 | 8.132 | 1.48749 / 70.2 | element 5 |
| 10 | -78.953 | 1.5 | 1.80518 / 25.4 | element 6 |
| 11 | 116.163 | 0.686 | air |  |
| 12 | 61.655 | 6 | 1.72916 / 54.7 | element 7 |
| 13 | 215.213 | d13 | air |  |
| 14 | infinity | 2.652 | air | stop |
| 15 | -57.402 | 2.614 | 1.80518 / 25.4 | element 8 |
| 16 | -33.824 | 1.3 | 1.48749 / 70.2 | element 9 |
| 17 | 40.039 | 2.632 | air |  |
| 18 | -84.149 | 1.3 | 1.48749 / 70.2 | element 10 |
| 19 | 33145.058 | d19 | air |  |
| 20 | 121.594 | 3.759 | 1.72916 / 54.7 | element 11 |
| 21 | -52.243 | 0.15 | air |  |
| 22 | 108.045 | 4.01 | 1.72916 / 54.7 | element 12 |
| 23 | -53.937 | 0.683 | air |  |
| 24 | -40.618 | 1.5 | 1.72151 / 29.2 | element 13 |
| 25 | 335.026 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46 | mm | 0.184 | printed | Table 3, Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 45.86 | mm | 0.276 | printed | Table 3, Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 63 | mm | 0.252 | printed | Table 3, Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 51.16 | mm | 0.378 | printed | Table 3, Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 88 | mm | 0.352 | printed | Table 3, Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 58.27 | mm | 0.528 | printed | Table 3, Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not count the diaphragm as a surface. It is surface 14 here, so the numbers behind
  it are one higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
