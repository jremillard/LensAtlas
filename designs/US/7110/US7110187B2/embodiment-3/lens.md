# Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.54 to 5.95

- lens: US7110187B2/embodiment-3
- source: US7110187B2
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 29.4
- f_number: 2.54 to 5.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus using
the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.12 to 29.4 mm at f/2.54
to 5.95. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 6.12 | 2.54 | 25.39 | 3.37 | 1.55 | 1.00287 |
| 2 | 16 | 3.96 | 6.37 | 12.55 | 3.26 | 1.006933 |
| 3 | 29.4 | 5.95 | 1.2 | 27.72 | 4.81 | 1.005603 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -56.4648 | 1.1 | 1.768 / 49.24 | element 1 |
| 2 | 7.6031 | 2.5 | air | asphere |
| 3 | 14.2915 | 2.1285 | 1.82114 / 24.06 | element 2, asphere |
| 4 | 49.6825 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 13.4092 | 1.7637 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -87.1251 | 0.1 | air | asphere |
| 8 | 6.3794 | 2.45 | 1.48749 / 70.23 | element 4 |
| 9 | 21.2955 | 2.6439 | 1.84666 / 23.78 | element 5 |
| 10 | 4.9368 | 2.5923 | air |  |
| 11 | 12.001 | 2.9 | 1.8061 / 40.9 | element 6 |
| 12 | 25.7249 | d12 | air |  |
| 13 | 20.409 | 2.235 | 1.58313 / 59.46 | element 7, asphere |
| 14 | -97.3305 | d14 | air | asphere |
| 15 | infinity | 0.95 | 1.54771 / 62.84 | plate |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.21 | -2.5033E-04 | 3.1022E-06 | -2.1255E-07 | 1.7398E-09 |
| 3 | 0.0455 | -2.3766E-05 | 1.1714E-06 | -6.1239E-08 | 4.2828E-10 |
| 6 | -14.9562 | 9.7047E-04 | -1.9353E-05 | 9.3475E-07 | 1.366E-08 |
| 7 | -0.1019 | 2.9948E-04 | 8.8986E-06 | -1.225E-07 | 4.7922E-08 |
| 13 | 0 | -1.208E-03 | 5.6796E-05 | -5.6965E-07 | 6.8543E-09 |
| 14 | 0 | -1.6435E-03 | 8.9772E-05 | -1.7621E-06 | 3.3608E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
