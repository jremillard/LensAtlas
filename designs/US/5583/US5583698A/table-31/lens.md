# Zoom lens, 10 elements, 4.042 to 40.024 mm, f/1.652 to 2.248

- lens: US5583698A/table-31
- source: US5583698A
- example: Table 31 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.042 to 40.024
- f_number: 1.652 to 2.248
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Aspherical zoom lens". It
has 10 elements and 5 aspheric surfaces. The focal length is 4.042 to 40.024 mm at f/1.652 to 2.248.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d5 | d10 | d12 | d17 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.042 | 2000 | 1.652 | 0.7 | 14.831 | 4.319 | 1.008 | 2.005636 |
| 2 | 20.351 | 2000 | 1.968 | 10.234 | 5.297 | 1.822 | 3.818 | 2.003165 |
| 3 | 40.024 | 2000 | 2.248 | 12.877 | 2.653 | 3.884 | 1.756 | 2.005246 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.612 | 1 | 1.80518 / 25.4 | element 1, asphere |
| 2 | 14.827 | 5.5 | 1.58913 / 61 | element 2 |
| 3 | -96.133 | 0.2 | air | asphere |
| 4 | 13.939 | 2.2 | 1.60311 / 60.7 | element 3 |
| 5 | 22.703 | d5 | air |  |
| 6 | 16.854 | 0.65 | 1.7725 / 49.6 | element 4 |
| 7 | 4.449 | 2.5 | air |  |
| 8 | -5.791 | 0.74 | 1.66547 / 55.2 | element 5 |
| 9 | 6.383 | 2 | 1.84666 / 23.9 | element 6 |
| 10 | -1281.18 | d10 | air |  |
| 11 | 18.006 | 1.75 | 1.5145 / 63.1 | element 7, asphere |
| 12 | -33.908 | d12 | air | asphere |
| 13 | -15.537 | 0.6 | 1.84666 / 23.9 | element 8 |
| 14 | 81.148 | 1.95 | 1.5145 / 63.1 | element 9 |
| 15 | -10.534 | 0.1 | air | asphere |
| 16 | 18.573 | 3.2 | 1.48749 / 66 | element 10 |
| 17 | -9.138 | d17 | air |  |
| 18 | infinity | 12 | 1.58913 / 61 | plate |
| 19 | infinity | 3.7 | 1.51633 / 64.1 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.88936E-07 | -1.46153E-08 | 1.60152E-10 | -6.67139E-13 |
| 3 | 0 | 3.58977E-07 | -7.69727E-09 | -3.72457E-11 | 1.24283E-12 |
| 11 | -2.50876 | -2.21435E-04 | -1.79214E-05 | 3.4799E-08 | -4.10409E-09 |
| 12 | 0 | -8.1327E-05 | -2.15024E-05 | 1.94455E-07 | -6.68018E-09 |
| 15 | -3.03824 | 3.21978E-05 | 1.1845E-05 | -1.49227E-07 | 5.35696E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.042 | mm | 0.0162 | printed | Table 31 in text.md |
| f_2 | focal length | position 2 | 20.351 | mm | 0.0814 | printed | Table 31 in text.md |
| f_3 | focal length | position 3 | 40.024 | mm | 0.16 | printed | Table 31 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom distances are those for an object at 2 m.
- The table was read by an AI from the text of the patent and traced before it was taken.
