# Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.52 to 5.91

- lens: US7110187B2/embodiment-6
- source: US7110187B2
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 29.4
- f_number: 2.52 to 5.91
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus using
the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.12 to 29.4 mm at f/2.52
to 5.91. The table gives 3 positions.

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
| 1 | 6.12 | 2.52 | 24.94 | 2.48 | 1.55 | 1.003719 |
| 2 | 16 | 3.93 | 6.22 | 11.53 | 3.38 | 1.006885 |
| 3 | 29.4 | 5.91 | 1.2 | 26.73 | 4.84 | 1.005475 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -76.8654 | 1.1 | 1.768 / 49.24 | element 1 |
| 2 | 7.4108 | 2.5 | air | asphere |
| 3 | 14.0757 | 2.1293 | 1.84666 / 23.78 | element 2 |
| 4 | 41.4176 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 13.799 | 1.75 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -50.2826 | 0.1 | air | asphere |
| 8 | 6.7747 | 2.45 | 1.48749 / 70.23 | element 4 |
| 9 | 24.2442 | 2.9616 | 1.84666 / 23.78 | element 5 |
| 10 | 4.9991 | 3 | air |  |
| 11 | 12.4312 | 2.9 | 1.8061 / 40.9 | element 6 |
| 12 | 27.2223 | d12 | air |  |
| 13 | 24.1955 | 2.4802 | 1.58313 / 59.46 | element 7, asphere |
| 14 | -54.5901 | d14 | air | asphere |
| 15 | infinity | 0.95 | 1.54771 / 62.84 | plate |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.21 | -2.1674E-04 | 1.3768E-06 | -1.2739E-07 | 1.0989E-09 |
| 6 | -14.9562 | 7.3613E-04 | -1.6406E-05 | 5.4791E-07 | 8.5828E-09 |
| 7 | -0.1019 | 1.1101E-04 | 5.5106E-06 | -9.8595E-08 | 2.2222E-08 |
| 13 | 0 | -1.08E-03 | 5.1316E-05 | -1.1275E-06 | 2.28E-08 |
| 14 | 0 | -1.4693E-03 | 8.1671E-05 | -2.2999E-06 | 4.6265E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
