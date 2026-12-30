# Zoom lens, 9 elements, 9.271 to 26.189 mm, f/2.8

- lens: US4906079A/embodiment-4
- source: US4906079A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.271 to 26.189
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 1
aspheric surface. The focal length is 9.271 to 26.189 mm at f/2.8. The table gives 3 positions.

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

| position | focal length | F-number | d4 | d8 | d10 | d25 |
|---|---|---|---|---|---|---|
| 1 | 9.271 | 2.8 | 0.6 | 0.8 | 11.979 | 0.2502827 |
| 2 | 15.578 | 2.8 | 6.49 | 1.33 | 5.559 | 0.2497918 |
| 3 | 26.189 | 2.8 | 11.247 | 0.8 | 1.332 | 0.2500809 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.6256 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 22.2778 | 0.6 | air | asphere |
| 3 | 17.1279 | 5.6 | 1.6968 / 55.52 | element 2 |
| 4 | -112.6184 | d4 | air |  |
| 5 | 25.0568 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 7.1988 | 2.6 | air |  |
| 7 | -14.8105 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 13.509 | d8 | air |  |
| 9 | 16.9942 | 2 | 1.84666 / 23.78 | element 5 |
| 10 | -84.8888 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 12.4241 | 4.0083 | 1.7495 / 35.27 | element 6 |
| 13 | -16.3307 | 0.15 | air |  |
| 14 | -12.795 | 1 | 1.84666 / 23.78 | element 7 |
| 15 | 13.1953 | 1.439 | air |  |
| 16 | 37.593 | 3 | 1.6968 / 55.52 | element 8 |
| 17 | -14.0396 | 0.15 | air |  |
| 18 | 33.3805 | 2.2 | 1.6968 / 55.52 | element 9 |
| 19 | -48.7903 | 5.4 | air |  |
| 20 | infinity | 8.6 | 1.51633 / 64.15 |  |
| 21 | infinity | 1 | 1.51633 / 64.15 |  |
| 22 | infinity | 4 | 1.54771 / 62.83 |  |
| 23 | infinity | 0.8 | air |  |
| 24 | infinity | 1.7 | 1.51633 / 64.15 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.0329E-06 | 2.4324E-07 | -1.7558E-09 | 6.9383E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_3 | focal length | position 3 | 26.189 | mm | 0.105 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The heading gives only a rounded range of focal lengths; the values without a printed counterpart
  are calculated from the table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.005 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
