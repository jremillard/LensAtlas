# Zoom lens, 15 elements, 9 to 72 mm, f/2 to 2.3

- lens: US5589986A/embodiment-1
- source: US5589986A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 72
- f_number: 2 to 2.3
- half_field_deg: 25 to 3.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 15 elements and 3
aspheric surfaces. The focal length is 9 to 72 mm at f/2 to 2.3, with a half field of 25 to 3.35
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 2 | 25 | 0.8 | 24.3166 | 11.947 | 8.295 | 1 |
| 2 | 25.5 | 2 | 9.35 | 15.0809 | 10.0356 | 10.236 | 10.0057 | 1 |
| 3 | 72 | 2.3 | 3.35 | 23.1166 | 2 | 16.158 | 4.0849 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.4014 | 1.4 | 1.80518 / 25.43 | element 1 |
| 2 | 42.3641 | 5.1 | 1.603 / 65.48 | element 2 |
| 3 | -490.5198 | 0.2 | air |  |
| 4 | 27.3753 | 1.4 | 1.71736 / 29.51 | element 3 |
| 5 | 18.5523 | 5.69 | 1.603 / 65.48 | element 4 |
| 6 | 55.8425 | d6 | air |  |
| 7 | 177.5974 | 1 | 1.7725 / 49.66 | element 5 |
| 8 | 10.905 | 3.89 | air |  |
| 9 | -20.5585 | 1 | 1.603 / 65.48 | element 6 |
| 10 | 17.2901 | 1.37 | air |  |
| 11 | 22.9593 | 2.5 | 1.84666 / 23.78 | element 7, asphere |
| 12 | -2032.2015 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 27.3212 | 2.5 | 1.6779 / 55.33 | element 8, asphere |
| 15 | -203.9975 | 1.5 | air |  |
| 16 | -83.0221 | 1 | 1.60342 / 38.01 | element 9 |
| 17 | 10.5002 | 4.2 | 1.603 / 65.48 | element 10 |
| 18 | -22.2095 | 0.8 | air |  |
| 19 | -123.011 | 1 | 1.60311 / 60.7 | element 11 |
| 20 | 15.2765 | 1.2 | 1.80518 / 25.43 | element 12 |
| 21 | 23.578 | d21 | air |  |
| 22 | 15.5533 | 4 | 1.603 / 65.48 | element 13 |
| 23 | -158.7039 | 0.15 | air |  |
| 24 | 29.8394 | 0.93 | 1.80518 / 25.43 | element 14 |
| 25 | 10.8391 | 2.32 | air |  |
| 26 | 11.3016 | 4.5 | 1.58913 / 61.18 | element 15, asphere |
| 27 | -185.6526 | d27 | air |  |
| 28 | infinity | 6 | 1.51633 / 64.15 | plate |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 1.5747E-05 | 9.9334E-08 | -1.9838E-09 |
| 14 | 0 | -3.7311E-05 | -1.549E-07 | 1.5564E-09 |
| 26 | 0 | -4.3618E-05 | -1.5699E-07 | -4.0177E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.06 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 25.5 | mm | 0.102 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.06 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 72 | mm | 0.288 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.06 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 16 is printed as 83.0221. Used here: -83.0221. Then all three focal lengths
  fit within 0.2 % and the image is at the printed distance; as printed there is no sharp image at
  that place.
- The table was read by an AI from the text of the patent and traced before it was taken.
