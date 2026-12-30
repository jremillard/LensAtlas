# Zoom lens, 11 elements, 28.973 to 135.27 mm, f/5.045 to 7.088

- lens: US6433938B1/embodiment-6
- source: US6433938B1
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.973 to 135.27
- f_number: 5.045 to 7.088
- half_field_deg: 38.25 to 8.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 11 elements and 2
aspheric surfaces. The focal length is 28.973 to 135.27 mm at f/5.045 to 7.088, with a half field of
38.25 to 8.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.973 | 5.045 | 38.25 | 0.9 | 17.765 | 8.502 | 40.418 |
| 2 | 62.246 | 6.289 | 18.5 | 15.348 | 9.137 | 4.404 | 56.153 |
| 3 | 135.27 | 7.088 | 8.7 | 28.764 | 0.984 | 1.992 | 65.684 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.526 | 2.55 | 1.80518 / 25.42 | element 1 |
| 2 | 52.919 | 7.15 | 1.48749 / 70.23 | element 2 |
| 3 | -199.548 | 0.2 | air |  |
| 4 | 38.385 | 4.78 | 1.713 / 53.87 | element 3 |
| 5 | 105.494 | d5 | air |  |
| 6 | 186.556 | 1.7 | 1.7725 / 49.6 | element 4 |
| 7 | 14.288 | 5.52 | air | asphere |
| 8 | -24.21 | 1.35 | 1.72916 / 54.68 | element 5 |
| 9 | 34.078 | 0.2 | air |  |
| 10 | 28.42 | 2.8 | 1.80809 / 22.76 | element 6 |
| 11 | -117.525 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 23.427 | 2.8 | 1.48749 / 70.23 | element 7 |
| 14 | -51.616 | 0.2 | air |  |
| 15 | 29.917 | 2.8 | 1.48749 / 70.23 | element 8 |
| 16 | -745.547 | 0.7 | air |  |
| 17 | -29.394 | 1.54 | 1.84666 / 23.78 | element 9 |
| 18 | -98.889 | d18 | air |  |
| 19 | 34.016 | 5 | 1.51633 / 64.14 | element 10 |
| 20 | -26.263 | 3.19 | air |  |
| 21 | -60.284 | 1.7 | 1.7859 / 44.2 | element 11, asphere |
| 22 | 54.165 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.1271E-06 | -5.6169E-08 | 8.0716E-10 | -3.5824E-12 |
| 21 | 0 | -4.973E-05 | -1.5483E-07 | 8.2867E-10 | -9.0402E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.973 | mm | 0.116 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 40.418 | mm | 0.173838 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 62.246 | mm | 0.249 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 56.153 | mm | 0.373476 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 135.27 | mm | 0.541 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 65.684 | mm | 0.81162 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the label "r_21" for the fourteenth surface; it is read as r_14.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0072 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
