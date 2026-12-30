# Zoom lens, 12 elements, 8.92 to 26.74 mm, f/2.86 to 3.07

- lens: US6124983A/embodiment-1
- source: US6124983A
- example: TABLES 1 and 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.92 to 26.74
- f_number: 2.86 to 3.07
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 2
aspheric surfaces. The focal length is 8.92 to 26.74 mm at f/2.86 to 3.07. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 8.92 | 2.86 | 1 | 13.13 | 5.65 | 0 | 4.090181 |
| 2 | 26.74 | 3.07 | 12.09 | 2.04 | 2.69 | 2.96 | 4.101238 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.445 | 1.5 | 1.84665 / 23.8 | element 1 |
| 2 | 28.354 | 5.08 | 1.71299 / 53.8 | element 2 |
| 3 | -1096.83 | 0.1 | air |  |
| 4 | 26.856 | 3.35 | 1.816 / 46.6 | element 3 |
| 5 | 81.531 | d5 | air |  |
| 6 | 267.108 | 1 | 1.834 / 37.1 | element 4 |
| 7 | 8.388 | 3.64 | air |  |
| 8 | -21.711 | 1 | 1.5168 / 64.2 | element 5 |
| 9 | 9.626 | 3.03 | 1.84665 / 23.8 | element 6 |
| 10 | 39.06 | d10 | air |  |
| 11 | infinity | 1.68 | air | stop |
| 12 | 10.7411 | 2.3 | 1.8061 / 40.7 | element 7, asphere |
| 13 | -43.694 | 1.2 | air |  |
| 14 | -105.268 | 0.7 | 1.76182 / 26.5 | element 8 |
| 15 | 11.86 | d15 | air |  |
| 16 | 19.767 | 0.7 | 1.84665 / 23.8 | element 9 |
| 17 | 10.096 | 2.96 | 1.64 / 60.1 | element 10 |
| 18 | -154.464 | 1.89 | air |  |
| 19 | 27.933 | 2.12 | 1.5938 / 61.4 | element 11, asphere |
| 20 | -31.241 | d20 | air |  |
| 21 | infinity | 13.9 | 1.5168 / 64.2 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.0612322 | -9.435711E-05 | -1.34965E-06 | 2.332748E-08 | -2.481641E-10 |
| 19 | -0.2569009 | -8.012595E-05 | 2.873836E-07 | -1.251052E-08 | 1.402755E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.92 | mm | 0.0357 | printed | TABLES 1 and 2 in text.md |
| f_2 | focal length | position 2 | 26.74 | mm | 0.107 | printed | TABLES 1 and 2 in text.md |
| fg2 | focal length of lens group 2, surfaces 6 to 10, divided by the root of the shortest times the longest focal length |  | -0.57 |  | 0.005 | printed | condition values of embodiment 1 in text.md |
| fg3 | focal length of lens group 3, surfaces 12 to 15, divided by the root of the shortest times the longest focal length |  | 1.74 |  | 0.014 | printed | condition values of embodiment 1 in text.md |
| fg4 | focal length of lens group 4, surfaces 16 to 20, divided by the root of the shortest times the longest focal length |  | 1.05 |  | 0.0084 | printed | condition values of embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric surfaces 12 and 19 are printed with the curvature C (four decimals); the radius here
  is 1/C.
- The number K of the patent is 1 + the usual conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
