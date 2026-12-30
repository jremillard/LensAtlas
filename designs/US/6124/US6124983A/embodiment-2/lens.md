# Zoom lens, 12 elements, 10.05 to 30.16 mm, f/2.83 to 3.08

- lens: US6124983A/embodiment-2
- source: US6124983A
- example: TABLES 3 and 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 10.05 to 30.16
- f_number: 2.83 to 3.08
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 2
aspheric surfaces. The focal length is 10.05 to 30.16 mm at f/2.83 to 3.08. The table gives 2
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
| 1 | 10.05 | 2.83 | 1 | 14.59 | 6.73 | 0 | 10.92311 |
| 2 | 30.16 | 3.08 | 13.36 | 2.23 | 3.08 | 3.64 | 10.93525 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.546 | 1.5 | 1.84665 / 23.8 | element 1 |
| 2 | 25.523 | 5.34 | 1.51741 / 52.4 | element 2 |
| 3 | -184.673 | 0.1 | air |  |
| 4 | 23.333 | 3.66 | 1.834 / 37.1 | element 3 |
| 5 | 79.795 | d5 | air |  |
| 6 | 92.514 | 1 | 1.834 / 37.1 | element 4 |
| 7 | 8.779 | 3.74 | air |  |
| 8 | -24.826 | 1.1 | 1.51741 / 52.4 | element 5 |
| 9 | 10.191 | 3.23 | 1.84665 / 23.8 | element 6 |
| 10 | 40.382 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 14.6199 | 2.02 | 1.8061 / 40.7 | element 7, asphere |
| 13 | -74.075 | 1.2 | air |  |
| 14 | -112.977 | 2 | 1.8348 / 42.7 | element 8 |
| 15 | 22.474 | d15 | air |  |
| 16 | -38.148 | 0.7 | 1.84665 / 23.8 | element 9 |
| 17 | 20.902 | 2.91 | 1.62041 / 60.3 | element 10 |
| 18 | -17.498 | 0.15 | air |  |
| 19 | 20.3252 | 2.26 | 1.5938 / 61.4 | element 11, asphere |
| 20 | -35.39 | d20 | air |  |
| 21 | infinity | 13.9 | 1.5168 / 64.2 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 2.7397788 | -1.504677E-04 | -2.68456E-06 | 2.754309E-08 | -1.8693E-10 |
| 19 | -0.8031919 | -2.140039E-05 | 2.638057E-07 | -1.364317E-08 | 1.950386E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.05 | mm | 0.0402 | printed | TABLES 3 and 4 in text.md |
| f_2 | focal length | position 2 | 30.16 | mm | 0.121 | printed | TABLES 3 and 4 in text.md |
| fg2 | focal length of lens group 2, surfaces 6 to 10, divided by the root of the shortest times the longest focal length |  | -0.58 |  | 0.005 | printed | condition values of embodiment 2 in text.md |
| fg3 | focal length of lens group 3, surfaces 12 to 15, divided by the root of the shortest times the longest focal length |  | 1.94 |  | 0.016 | printed | condition values of embodiment 2 in text.md |
| fg4 | focal length of lens group 4, surfaces 16 to 20, divided by the root of the shortest times the longest focal length |  | 1.09 |  | 0.0087 | printed | condition values of embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric surfaces 12 and 19 are printed with the curvature C (four decimals); the radius here
  is 1/C.
- The number K of the patent is 1 + the usual conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
