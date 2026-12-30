# Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.55 to 5.94

- lens: US7110187B2/embodiment-1
- source: US7110187B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 29.4
- f_number: 2.55 to 5.94
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus using
the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.12 to 29.4 mm at f/2.55
to 5.94. The table gives 3 positions.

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
| 1 | 6.12 | 2.55 | 25.33 | 2.02 | 1.55 | 0.9996808 |
| 2 | 16 | 3.93 | 6.17 | 10.63 | 3.75 | 1.003921 |
| 3 | 29.4 | 5.94 | 1.2 | 25.97 | 5.01 | 1.016859 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -57.9168 | 1.1 | 1.76802 / 49.24 | element 1 |
| 2 | 7.6241 | 2.5 | air | asphere |
| 3 | 14.8063 | 2.1576 | 1.84666 / 23.78 | element 2 |
| 4 | 50.2409 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 13.1884 | 1.9014 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -840.7341 | 0.1 | air | asphere |
| 8 | 6.4514 | 3.3914 | 1.48749 / 70.23 | element 4 |
| 9 | 71.1543 | 3.1 | 1.82114 / 24.06 | element 5 |
| 10 | 5.1286 | 2.7667 | air | asphere |
| 11 | 9.7367 | 2.9 | 1.6668 / 33 | element 6 |
| 12 | 25.9941 | d12 | air |  |
| 13 | 23.4382 | 2.0449 | 1.58313 / 59.46 | element 7, asphere |
| 14 | -58.1099 | d14 | air | asphere |
| 15 | infinity | 0.95 | 1.54771 / 62.84 | plate |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.21 | -2.183E-04 | 8.1953E-07 | -9.2255E-08 | 6.7644E-10 |
| 6 | -14.9562 | 1.1095E-03 | -2.0903E-05 | 1.0712E-06 | 3.2104E-09 |
| 7 | -0.1019 | 3.9137E-04 | 9.7574E-06 | -6.948E-08 | 4.1396E-08 |
| 10 | 0.014 | 2.7213E-04 | 1.9577E-05 | -8.937E-07 | 6.7425E-08 |
| 13 | 0 | -1.0251E-03 | 5.6208E-05 | -1.0253E-06 | 1.8728E-08 |
| 14 | 0 | -1.2958E-03 | 8.0593E-05 | -1.9831E-06 | 4.1178E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
