# Zoom lens, 19 elements, 7.8 to 52.35 mm, f/2.84

- lens: US5933281A/embodiment-1
- source: US5933281A
- example: Embodiment 1, TABLE 1 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 7.8 to 52.35
- f_number: 2.84
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 19 elements and 2
aspheric surfaces. The focal length is 7.8 to 52.35 mm at f/2.84. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K; here K is the usual conic constant.
- Surface 1 is the frame of the filter; it does not bend light.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d8 | d16 | d22 | d27 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 7.8 | not given | 0.79674 | 9.73443 | 0.58097 | 7.78114 | 25.20443 |
| 2 | 52.35 | 2.84 | 19.59573 | 0.82963 | 18.54715 | 1.18423 | 33.99531 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.77 | air |  |
| 2 | infinity | 2.5 | 1.5168 / 64.1 | element 1 |
| 3 | infinity | 0.8 | air |  |
| 4 | 68.2442 | 1.5 | 1.860741 / 23.01 | element 2 |
| 5 | 33.7783 | 11.8 | 1.593189 / 67.87 | element 3 |
| 6 | -343.7562 | 0.05 | air |  |
| 7 | 27.005 | 7 | 1.748099 / 52.3 | element 4 |
| 8 | 67.2635 | d8 | air |  |
| 9 | 112.5317 | 1.2 | 1.840421 / 43.35 | element 5, asphere |
| 10 | 9.5639 | 4.3 | air |  |
| 11 | -20.7077 | 0.8 | 1.840421 / 43.35 | element 6 |
| 12 | 9.976 | 3.5 | 1.69911 / 27.83 | element 7 |
| 13 | -10.6698 | 0.3 | air |  |
| 14 | -9.7544 | 0.8 | 1.840421 / 43.35 | element 8 |
| 15 | 17.0776 | 2.5 | 1.74 / 28.19 | element 9 |
| 16 | -283.817 | d16 | air |  |
| 17 | infinity | 1.5 | air | stop |
| 18 | 65.0682 | 4.5 | 1.48749 / 70.41 | element 10 |
| 19 | -7.1783 | 1 | 1.772789 / 49.45 | element 11 |
| 20 | -15.2368 | 0.054 | air |  |
| 21 | -103.0597 | 2.7 | 1.48749 / 70.41 | element 12 |
| 22 | -12.2145 | d22 | air |  |
| 23 | -19.0418 | 1 | 1.748099 / 52.3 | element 13 |
| 24 | 73.3497 | 0.2 | air |  |
| 25 | 28.2941 | 5 | 1.6727 / 32.17 | element 14 |
| 26 | -12.8238 | 0.8 | 1.713 / 53.93 | element 15 |
| 27 | -337.8415 | d27 | air |  |
| 28 | 26.5356 | 3.5 | 1.51835 / 60.23 | element 16 |
| 29 | -46.5262 | 0.1 | air | asphere |
| 30 | 396.0539 | 1 | 1.860741 / 23.01 | element 17 |
| 31 | 18.1581 | 3.7 | 1.49782 / 82.52 | element 18 |
| 32 | -56.1679 | 0.1 | air |  |
| 33 | 41.0877 | 3.7 | 1.49782 / 82.52 | element 19 |
| 34 | -45.1588 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 1.859E-05 | 4.6947E-07 | -7.2232E-09 | 2.7844E-11 |
| 29 | 0 | 3.3924E-05 | 7.1976E-10 | -3.199E-10 | 2.0128E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.8 | mm | 0.0312 | printed | Embodiment 1, TABLE 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 25.20443 | mm | 0.0468 | printed | Embodiment 1, TABLE 1 in text.md |
| f_2 | focal length | position 2 | 52.35 | mm | 0.209 | printed | Embodiment 1, TABLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 33.99531 | mm | 0.3141 | printed | Embodiment 1, TABLE 1 in text.md |
| fg1 | focal length of group 1, surfaces 4 to 8 |  | 42.189 | mm | 0.02 | printed | TABLE 4 in text.md |
| fg2 | focal length of group 2, surfaces 9 to 16 |  | -5.108 | mm | 0.02 | printed | TABLE 4 in text.md |
| fg3 | focal length of group 3, surfaces 17 to 22 |  | 18.854 | mm | 0.02 | printed | TABLE 4 in text.md |
| fg4 | focal length of group 4, surfaces 23 to 27 |  | -38.045 | mm | 0.02 | printed | TABLE 4 in text.md |
| fg5 | focal length of group 5, surfaces 28 to 34 |  | 24.115 | mm | 0.02 | printed | TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
