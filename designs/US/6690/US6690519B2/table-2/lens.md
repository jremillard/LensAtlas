# Zoom lens, 16 elements, 29 to 290 mm, f/3.4 to 6.2

- lens: US6690519B2/table-2
- source: US6690519B2
- example: Embodiment 2 (Table 2) in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 290
- f_number: 3.4 to 6.2
- half_field_deg: 38 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "High-magnification zoom lens system". It has 16
elements and 3 aspheric surfaces. The focal length is 29 to 290 mm at f/3.4 to 6.2, with a half
field of 38 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d21 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.4 | 38 | 1.96 | 27.39 | 3.76 | 8.71 | 38.6 |
| 2 | 75 | 5.1 | 15.5 | 26.73 | 14.57 | 5.24 | 3.15 | 69.64 |
| 3 | 290 | 6.2 | 4.1 | 69.14 | 2.25 | 5.74 | 1 | 90.38 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.092 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 76.058 | 0.24 | air |  |
| 3 | 72.983 | 8.04 | 1.497 / 81.6 | element 2 |
| 4 | -1587.356 | 0.2 | air |  |
| 5 | 82.558 | 4.76 | 1.72916 / 54.7 | element 3 |
| 6 | 202.509 | d6 | air |  |
| 7 | 73.232 | 0.1 | 1.527 / 43.7 | element 4, asphere |
| 8 | 66.041 | 1 | 1.83481 / 42.7 | element 5 |
| 9 | 18.459 | 7.26 | air |  |
| 10 | -42.694 | 0.9 | 1.7725 / 49.6 | element 6 |
| 11 | 68.491 | 0.1 | air |  |
| 12 | 34.917 | 5.35 | 1.84666 / 23.8 | element 7 |
| 13 | -46.673 | 1.27 | air |  |
| 14 | -27.337 | 0.9 | 1.816 / 46.6 | element 8 |
| 15 | 902.144 | d15 | air |  |
| 16 | infinity | 0.7 | air | stop |
| 17 | 23.36 | 5.52 | 1.618 / 63.4 | element 9 |
| 18 | -68.725 | 0.6 | air |  |
| 19 | 39.295 | 4.74 | 1.58913 / 61.2 | element 10, asphere |
| 20 | -32.131 | 0.9 | 1.84666 / 23.8 | element 11 |
| 21 | 134.355 | d21 | air |  |
| 22 | -43.267 | 2.47 | 1.80518 / 25.4 | element 12 |
| 23 | -20.932 | 0.8 | 1.804 / 46.6 | element 13 |
| 24 | -147.841 | d24 | air |  |
| 25 | 31.242 | 4.64 | 1.53172 / 48.9 | element 14 |
| 26 | -31.242 | 1.7 | air |  |
| 27 | -48.586 | 0.4 | 1.527 / 43.7 | element 15, asphere |
| 28 | -30.146 | 0.9 | 1.83481 / 42.7 | element 16 |
| 29 | 85.687 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.4927E-06 | -1.2052E-08 | 3.8422E-11 | -3.6849E-14 |
| 19 | 0 | -8.2665E-06 | -1.1692E-08 | -6.0296E-11 | -1.9044E-13 |
| 27 | 0 | -4.8064E-05 | -7.7508E-08 | 1.4467E-10 | -1.128E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 2 (Table 2) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.6 | mm | 0.12 | printed | Embodiment 2 (Table 2) in text.md |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | Embodiment 2 (Table 2) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 69.64 | mm | 0.12 | printed | Embodiment 2 (Table 2) in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | Embodiment 2 (Table 2) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 90.38 | mm | 0.12 | printed | Embodiment 2 (Table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 2 is printed as 79.058. It is taken as 76.058: only so do all three focal lengths and back
  focal lengths follow. As printed the longest focal length is 16 % off.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0072 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
