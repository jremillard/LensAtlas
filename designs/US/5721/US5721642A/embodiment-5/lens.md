# Zoom lens, 14 elements, 19.546 to 34 mm, f/2.88

- lens: US5721642A/embodiment-5
- source: US5721642A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 8
- object: finite
- focal_length_mm: 19.546 to 34
- f_number: 2.88
- half_field_deg: 47.63 to 31.965
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 14 elements and 1 aspheric
surface. The focal length is 19.546 to 34 mm at f/2.88, with a half field of 47.63 to 31.965
degrees. The table gives 8 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image.

| position | focal length | object distance | F-number | half field (deg) | d8 | d11 | d13 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 20.5 | infinity | 2.88 | 47.63 | 19.41514 | 3.64652 | 1.3 | 11.2996 | 38.04912 |
| 2 | 24 | infinity | 2.88 | 42 | 12.67603 | 8.11874 | 3.56689 | 9.03271 | 40.31604 |
| 3 | 28 | infinity | 2.88 | 37.27 | 7.0032 | 11.05741 | 6.30106 | 6.29854 | 43.05025 |
| 4 | 34 | infinity | 2.88 | 31.965 | 1.42703 | 12.60499 | 10.32964 | 2.26996 | 47.07892 |
| 5 | 19.546 | 360.951 | not given | not given | 22.06199 | 0.99967 | 1.3 | 11.2996 | 38.04911 |
| 6 | 22.879 | 360.951 | not given | not given | 15.27809 | 5.51668 | 3.56689 | 9.03271 | 40.31604 |
| 7 | 26.623 | 360.9509 | not given | not given | 9.61057 | 8.45003 | 6.30106 | 6.29854 | 43.05025 |
| 8 | 32.074 | 360.9509 | not given | not given | 4.07782 | 9.9542 | 10.32964 | 2.26996 | 47.07892 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.0946 | 2.5 | 1.77279 / 49.5 | element 1, asphere |
| 2 | 18.5508 | 12.8994 | air |  |
| 3 | -69.9954 | 2 | 1.78797 / 47.5 | element 2 |
| 4 | 52.6057 | 3.083 | air |  |
| 5 | -206.1849 | 3.0425 | 1.75692 / 31.6 | element 3 |
| 6 | -68.5671 | 0.2 | air |  |
| 7 | 38.2998 | 5.479 | 1.75692 / 31.6 | element 4 |
| 8 | 71.0594 | d8 | air |  |
| 9 | 49.2052 | 1.2 | 1.71736 / 29.5 | element 5 |
| 10 | 25.8105 | 5.394 | 1.5186 / 70 | element 6 |
| 11 | -60.9739 | d11 | air |  |
| 12 | 50.6519 | 2.8567 | 1.713 / 53.9 | element 7 |
| 13 | 834.2608 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -42.6372 | 1.2 | 1.7481 / 52.3 | element 8 |
| 16 | 34.134 | 2.7374 | 1.80518 / 25.4 | element 9 |
| 17 | 131.5213 | d17 | air |  |
| 18 | 63.4331 | 3.8965 | 1.65844 / 50.8 | element 10 |
| 19 | -58.1149 | 1.5 | air |  |
| 20 | 55.4961 | 2 | 1.7847 / 26.1 | element 11 |
| 21 | 28.4509 | 2.2469 | air |  |
| 22 | 140.8853 | 2.8147 | 1.79668 / 45.4 | element 12 |
| 23 | -161.0326 | 0.2 | air |  |
| 24 | 111.3437 | 6.3885 | 1.6228 / 57 | element 13 |
| 25 | -24.7081 | 1.7 | 1.86074 / 23 | element 14 |
| 26 | -66.6294 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.9675E-06 | 7.7738E-09 | -1.2284E-11 | 1.8402E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.5 | mm | 0.082 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 28 | mm | 0.112 | printed | Embodiment 5 in text.md |
| f_4 | focal length | position 4 | 34 | mm | 0.136 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The near positions: the patent prints the distance from the object to the image plane. The object
  distance from surface 1 is calculated from it. The traced image then falls on the same plane as at
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
