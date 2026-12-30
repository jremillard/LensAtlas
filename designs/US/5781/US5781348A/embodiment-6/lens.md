# Zoom lens, 13 elements, 38.99 to 184.266 mm, f/4.05 to 11.01

- lens: US5781348A/embodiment-6
- source: US5781348A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.99 to 184.266
- f_number: 4.05 to 11.01
- half_field_deg: 29.56 to 6.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 38.99 to 184.266 mm at f/4.05 to 11.01, with a half field of
29.56 to 6.55 degrees. The table gives 3 positions.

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
| 1 | 38.99 | 4.05 | 29.56 | 2.1569 | 5.0452 | 2.4697 | 17.6099 | 7.951 |
| 2 | 75.4021 | 6.41 | 15.54 | 13.4164 | 3.0718 | 4.4431 | 10.3507 | 28.0463 |
| 3 | 184.266 | 11.01 | 6.55 | 31.3238 | 1.5181 | 5.9968 | 1.8987 | 74.1264 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.01206 | 4.039 | 1.48749 / 70.41 | element 1 |
| 2 | -52.29252 | 1.389 | 1.86074 / 23.01 | element 2 |
| 3 | -86.55245 | d3 | air |  |
| 4 | -44.58813 | 1.01 | 1.84042 / 43.35 | element 3 |
| 5 | 21.23473 | 0.884 | air |  |
| 6 | 18.10575 | 2.903 | 1.76182 / 26.55 | element 4 |
| 7 | -58.17945 | 0.757 | air |  |
| 8 | -20.44479 | 1.01 | 1.84042 / 43.35 | element 5 |
| 9 | -497.50686 | d9 | air |  |
| 10 | -578.28121 | 2.272 | 1.5168 / 64.2 | element 6 |
| 11 | -19.02114 | d11 | air |  |
| 12 | infinity | 2.272 | air | stop |
| 13 | -42.0736 | 1.262 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -63.1068 | 0.379 | air |  |
| 15 | 27.57729 | 3.66 | 1.48749 / 70.41 | element 8 |
| 16 | -15.48975 | 1.01 | 1.86074 / 23.01 | element 9 |
| 17 | -26.09981 | 1.767 | air |  |
| 18 | -37.31372 | 1.641 | 1.49108 / 57.57 | element 10 |
| 19 | -27.41089 | d19 | air |  |
| 20 | -93.48459 | 3.282 | 1.80458 / 25.5 | element 11 |
| 21 | -20.84985 | 2.272 | air |  |
| 22 | -17.45299 | 1.262 | 1.835 / 42.97 | element 12 |
| 23 | -142.31147 | 2.903 | air |  |
| 24 | -22.20848 | 1.515 | 1.788 / 47.5 | element 13 |
| 25 | -133.79268 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.6687 | -1.8842E-05 | -9.3456E-08 | -3.7395E-10 | 1.029E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.99 | mm | 0.156 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.951 | mm | 0.23394 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 75.4021 | mm | 0.302 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.0463 | mm | 0.4524126 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 184.266 | mm | 0.737 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 74.1264 | mm | 1.105596 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
