# Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.5 to 5.86

- lens: US7110187B2/embodiment-4
- source: US7110187B2
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 29.4
- f_number: 2.5 to 5.86
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus using
the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.12 to 29.4 mm at f/2.5
to 5.86. The table gives 3 positions.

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
| 1 | 6.12 | 2.5 | 24.42 | 4.28 | 1.55 | 1.00546 |
| 2 | 16 | 3.84 | 5.59 | 12.19 | 4.47 | 1.009405 |
| 3 | 29.4 | 5.86 | 1 | 28.18 | 5.2 | 1.005611 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.7842 | 1.1 | 1.77377 / 47.17 | element 1, asphere |
| 2 | 7.5287 | 2.5 | air | asphere |
| 3 | 12.9107 | 2.3003 | 1.84666 / 23.78 | element 2 |
| 4 | 32.32 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 14.4642 | 1.9406 | 1.58913 / 61.25 | element 3, asphere |
| 7 | -35.0373 | 0.1 | air | asphere |
| 8 | 8.3746 | 3.5696 | 1.6968 / 55.53 | element 4 |
| 9 | -11.4282 | 1.8 | 1.801 / 34.97 | element 5 |
| 10 | 5.4359 | 1.2 | air |  |
| 11 | 13.3804 | 2.6 | 1.72916 / 54.68 | element 6 |
| 12 | 65.7185 | d12 | air |  |
| 13 | 15.132 | 2.6492 | 1.48749 / 70.44 | element 7, asphere |
| 14 | 289.169 | d14 | air | asphere |
| 15 | infinity | 0.95 | 1.54771 / 62.84 | plate |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.3281E-04 | -8.9083E-07 | -2.2591E-09 | 0 |
| 2 | -0.21 | -1.0273E-05 | 1.3895E-06 | -7.8538E-08 | -2.6185E-10 |
| 6 | -14.9562 | 4.9678E-04 | -2.4302E-05 | 7.3888E-07 | -3.1054E-08 |
| 7 | -0.1019 | -1.1737E-04 | -7.409E-06 | 1.9176E-07 | -2.0363E-08 |
| 13 | 0 | -1.169E-03 | 1.0228E-04 | -4.059E-06 | 7.2366E-08 |
| 14 | 0 | -1.786E-03 | 1.5734E-04 | -6.355E-06 | 1.1393E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
