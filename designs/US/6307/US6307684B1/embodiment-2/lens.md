# Zoom lens, 8 elements, 27.308 to 72.364 mm, f/4.53 to 10.24

- lens: US6307684B1/embodiment-2
- source: US6307684B1
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 27.308 to 72.364
- f_number: 4.53 to 10.24
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 27.308 to 72.364 mm at f/4.53 to 10.24. The table gives 3
positions.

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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d4 | d11 | d16 |
|---|---|---|---|---|---|
| 1 | 27.308 | 4.53 | 2.57 | 7.7 | 5.8 |
| 2 | 43.063 | 6.68 | 5.99 | 3.99 | 17.21 |
| 3 | 72.364 | 10.24 | 10.63 | 1.1 | 36.36 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.595 | 2.63 | 1.72 / 43.69 | element 1 |
| 2 | 36.942 | 1.12 | air |  |
| 3 | 43.047 | 1 | 1.84666 / 23.78 | element 2 |
| 4 | 16.988 | d4 | air |  |
| 5 | infinity | 0.64 | air | stop |
| 6 | -10.489 | 1.49 | 1.755 / 52.32 | element 3 |
| 7 | -30.286 | 0.21 | air |  |
| 8 | 19.885 | 2.41 | 1.48749 / 70.23 | element 4 |
| 9 | -19.797 | 0.37 | air |  |
| 10 | -83.248 | 2.9 | 1.56384 / 60.67 | element 5, asphere |
| 11 | -11.055 | d11 | air |  |
| 12 | -13.377 | 0.15 | 1.52288 / 52.5 | element 6, asphere |
| 13 | -16.62 | 2.55 | 1.71736 / 29.51 | element 7 |
| 14 | -12.597 | 1.6 | air |  |
| 15 | -9.672 | 1.3 | 1.72916 / 54.68 | element 8 |
| 16 | -165.291 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.31 | -3.06687E-04 | 5.89194E-06 | -7.10315E-07 | 2.84264E-08 |
| 12 | 0.524 | 1.9691E-04 | 2.24386E-06 | -3.06457E-08 | 3.63029E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.308 | mm | 0.109 | printed | Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.8 | mm | 0.163848 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 43.063 | mm | 0.172 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.21 | mm | 0.258378 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 72.364 | mm | 0.289 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.36 | mm | 0.434184 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints A4 and A8 of surface 10 and A8 of surface 12 without a minus sign. They were read
  as negative, as in Embodiments 1 and 3: only then do the rays meet at the image.
- The Abbe number of surface 13 is printed as "29.Si" and was read as 29.51, as in Embodiment 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
