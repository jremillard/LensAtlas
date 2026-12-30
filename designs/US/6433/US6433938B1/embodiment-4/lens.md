# Zoom lens, 11 elements, 28.973 to 135.305 mm, f/4.726 to 7.104

- lens: US6433938B1/embodiment-4
- source: US6433938B1
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.973 to 135.305
- f_number: 4.726 to 7.104
- half_field_deg: 38.25 to 8.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 11 elements and 2
aspheric surfaces. The focal length is 28.973 to 135.305 mm at f/4.726 to 7.104, with a half field
of 38.25 to 8.75 degrees. The table gives 3 positions.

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
| 1 | 28.973 | 4.726 | 38.25 | 0.9 | 20.73 | 11.191 | 42.479 |
| 2 | 62.282 | 6.038 | 18.5 | 16.536 | 9.705 | 5.179 | 60.445 |
| 3 | 135.305 | 7.104 | 8.75 | 32.97 | 1.137 | 2.199 | 73.393 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.068 | 2.7 | 1.80518 / 25.42 | element 1 |
| 2 | 65.291 | 6.9 | 1.48749 / 70.23 | element 2 |
| 3 | -184.746 | 0.2 | air |  |
| 4 | 43.593 | 4.78 | 1.713 / 53.87 | element 3 |
| 5 | 105.776 | d5 | air |  |
| 6 | 131.052 | 1.75 | 1.7725 / 49.6 | element 4 |
| 7 | 15.268 | 5.65 | air | asphere |
| 8 | -25.195 | 1.5 | 1.72916 / 54.68 | element 5 |
| 9 | 52.349 | 0.2 | air |  |
| 10 | 35.965 | 2.9 | 1.80809 / 22.76 | element 6 |
| 11 | -103.144 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 43.288 | 2.8 | 1.48749 / 70.23 | element 7 |
| 14 | -54.349 | 0.2 | air |  |
| 15 | 31.339 | 2.8 | 1.48749 / 70.23 | element 8 |
| 16 | -202.719 | 2.634 | air |  |
| 17 | -39.405 | 1.54 | 1.84666 / 23.78 | element 9 |
| 18 | -312.358 | d18 | air |  |
| 19 | 24.576 | 5.9 | 1.51633 / 64.14 | element 10 |
| 20 | -33.149 | 2.594 | air |  |
| 21 | 315.704 | 1.7 | 1.75512 / 45.6 | element 11, asphere |
| 22 | 27.892 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -3.0861E-07 | 1.5585E-08 | -3.2655E-11 | 2.666E-12 |
| 21 | 0 | -3.7356E-05 | -5.9313E-08 | -1.3911E-10 | 8.6456E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.973 | mm | 0.116 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 42.479 | mm | 0.173838 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 62.282 | mm | 0.249 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 60.445 | mm | 0.373692 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 135.305 | mm | 0.541 | printed | Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 73.393 | mm | 0.81183 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the label "r_20" for the tenth surface; it is read as r_10.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0059 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
