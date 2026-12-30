# Zoom lens, 12 elements, 28.967 to 135.28 mm, f/4.928 to 7.177

- lens: US6433938B1/embodiment-11
- source: US6433938B1
- example: Embodiment 11 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.967 to 135.28
- f_number: 4.928 to 7.177
- half_field_deg: 38.1 to 8.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 12 elements and 1
aspheric surface. The focal length is 28.967 to 135.28 mm at f/4.928 to 7.177, with a half field of
38.1 to 8.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 28.967 | 4.928 | 38.1 | 0.9 | 17.536 | 10.138 | 38.288 |
| 2 | 62.272 | 6.174 | 18.55 | 16.214 | 8.141 | 3.951 | 58.5 |
| 3 | 135.28 | 7.177 | 8.75 | 32.97 | 1.386 | 0.855 | 75.361 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 213.992 | 2.7 | 1.80518 / 25.42 | element 1 |
| 2 | 52.239 | 6.75 | 1.56384 / 60.67 | element 2 |
| 3 | -274.542 | 0.2 | air |  |
| 4 | 43.295 | 4.6 | 1.60562 / 43.7 | element 3 |
| 5 | 194.322 | d5 | air |  |
| 6 | 228.798 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 15.51 | 4.358 | air |  |
| 8 | -53.699 | 1.5 | 1.713 / 53.87 | element 5 |
| 9 | 37.564 | 0.2 | air |  |
| 10 | 26.272 | 3.45 | 1.84666 / 23.78 | element 6 |
| 11 | -104.639 | 0.85 | air |  |
| 12 | -38.725 | 1.35 | 1.7725 / 49.6 | element 7 |
| 13 | -6672.969 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 44.199 | 2.8 | 1.48749 / 70.23 | element 8 |
| 16 | -46.651 | 0.2 | air |  |
| 17 | 28.178 | 2.8 | 1.48749 / 70.23 | element 9 |
| 18 | -602.831 | 4.212 | air |  |
| 19 | -33.98 | 1.54 | 1.80809 / 22.76 | element 10 |
| 20 | -215.45 | d20 | air |  |
| 21 | 36.879 | 4.9 | 1.51633 / 64.14 | element 11 |
| 22 | -42.083 | 8.329 | air |  |
| 23 | -251.989 | 1.7 | 1.762 / 40.1 | element 12, asphere |
| 24 | 104.273 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | -2.566E-05 | -4.963E-08 | -3.0611E-11 | -8.3544E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.967 | mm | 0.116 | printed | Embodiment 11 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.288 | mm | 0.173802 | printed | Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 62.272 | mm | 0.249 | printed | Embodiment 11 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 58.5 | mm | 0.373632 | printed | Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 135.28 | mm | 0.541 | printed | Embodiment 11 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 75.361 | mm | 0.81168 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0044 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
