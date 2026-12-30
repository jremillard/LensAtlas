# Zoom lens, 13 elements, 39.0148 to 184.2538 mm, f/4.03 to 10.95

- lens: US5781348A/embodiment-7
- source: US5781348A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39.0148 to 184.2538
- f_number: 4.03 to 10.95
- half_field_deg: 29.43 to 6.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 39.0148 to 184.2538 mm at f/4.03 to 10.95, with a half field
of 29.43 to 6.54 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39.0148 | 4.03 | 29.43 | 2.1456 | 5.0951 | 2.4777 | 18.6071 | 7.9276 |
| 2 | 75.6936 | 6.31 | 15.53 | 13.1337 | 3.0629 | 4.5099 | 11.0761 | 27.9017 |
| 3 | 126.2536 | 8.6 | 9.44 | 23.1364 | 1.9452 | 5.6277 | 5.9943 | 50.1922 |
| 4 | 184.2538 | 10.95 | 6.54 | 29.8573 | 1.8932 | 5.6796 | 1.8932 | 75.5528 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.3666 | 4.039 | 1.48749 / 70.41 | element 1 |
| 2 | -44.0029 | 1.389 | 1.84666 / 23.83 | element 2 |
| 3 | -71.5087 | d3 | air |  |
| 4 | -37.3341 | 1.01 | 1.835 / 42.97 | element 3 |
| 5 | 22.4608 | 0.884 | air |  |
| 6 | 18.7866 | 2.966 | 1.80518 / 25.46 | element 4 |
| 7 | -59.742 | 0.694 | air |  |
| 8 | -22.4443 | 1.01 | 1.835 / 42.97 | element 5 |
| 9 | 301.914 | d9 | air |  |
| 10 | 484.6795 | 2.146 | 1.48749 / 70.45 | element 6 |
| 11 | -19.1613 | d11 | air |  |
| 12 | infinity | 2.272 | air | stop |
| 13 | -40.8344 | 1.262 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -63.1068 | 0.884 | air |  |
| 15 | 27.9496 | 3.155 | 1.48749 / 70.41 | element 8 |
| 16 | -15.3979 | 1.01 | 1.84666 / 23.83 | element 9 |
| 17 | -26.1317 | 1.767 | air |  |
| 18 | -35.2952 | 1.641 | 1.49108 / 57.57 | element 10 |
| 19 | -26.4292 | d19 | air |  |
| 20 | -68.6289 | 3.282 | 1.84666 / 23.83 | element 11 |
| 21 | -23.409 | 0.189 | air |  |
| 22 | -47.9518 | 1.262 | 1.835 / 42.97 | element 12 |
| 23 | -443.8415 | 4.922 | air |  |
| 24 | -15.1363 | 1.515 | 1.8042 / 46.51 | element 13 |
| 25 | -155.1574 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.6965 | -2.11448E-05 | -2.10943E-08 | -3.40864E-09 | 4.21496E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.0148 | mm | 0.156 | printed | Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.9276 | mm | 0.2340888 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 75.6936 | mm | 0.303 | printed | Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.9017 | mm | 0.4541616 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 126.2536 | mm | 0.505 | printed | Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.1922 | mm | 0.7575216 | printed | Embodiment 7 in text.md |
| f_4 | focal length | position 4 | 184.2538 | mm | 0.737 | printed | Embodiment 7 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 75.5528 | mm | 1.1055228 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
