# Zoom lens, 12 elements, 5.877 to 61.008 mm, f/2.8 to 3.92

- lens: US6587281B2/embodiment-4
- source: US6587281B2
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.877 to 61.008
- f_number: 2.8 to 3.92
- half_field_deg: 30.3 to 3.07
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom image pickup optical system". It has
12 elements and 2 aspheric surfaces. The focal length is 5.877 to 61.008 mm at f/2.8 to 3.92, with a
half field of 30.3 to 3.07 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.877 | 2.8 | 30.3 | 0.6 | 22.66 | 4.81 | 3.89 | 6.17 | 1 |
| 2 | 15.917 | 3.11 | not given | 11.88 | 10.06 | 2.87 | 4.56 | 7.94 | 1 |
| 3 | 61.008 | 3.92 | 3.07 | 21.67 | 2.09 | 0.69 | 12.26 | 1.77 | 1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.604 | 1.42 | 1.84666 / 23.78 | element 1 |
| 2 | 27.497 | 5.47 | 1.6516 / 58.55 | element 2 |
| 3 | 554.374 | 0.09 | air |  |
| 4 | 25.359 | 3.19 | 1.72916 / 54.68 | element 3 |
| 5 | 67.717 | d5 | air |  |
| 6 | 38.745 | 0.95 | 1.816 / 46.62 | element 4 |
| 7 | 7.357 | 5.51 | air |  |
| 8 | -26.317 | 0.73 | 1.51742 / 52.43 | element 5 |
| 9 | 9.26 | 2.74 | 1.84666 / 23.78 | element 6 |
| 10 | 35.535 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 9.386 | 3.37 | 1.6935 / 53.2 | element 7, asphere |
| 13 | -42.113 | 0.1 | air |  |
| 14 | 12.263 | 1.8 | 1.72342 / 37.95 | element 8 |
| 15 | 353.462 | 0.77 | 1.84666 / 23.78 | element 9 |
| 16 | 6.3 | d16 | air |  |
| 17 | -10.184 | 0.9 | 1.80518 / 25.42 | element 10 |
| 18 | -13.515 | 0.1 | air |  |
| 19 | 13.351 | 2.63 | 1.58913 / 61.25 | element 11, asphere |
| 20 | -18.066 | d20 | air |  |
| 21 | infinity | 3.5 | 1.51633 / 64.14 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0.358 | -2.11486E-04 | -1.78509E-06 | -1.45368E-08 |
| 19 | -0.651 | -6.76701E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.877 | mm | 0.0235 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1 | mm | 0.03 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 15.917 | mm | 0.0637 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1 | mm | 0.03 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 61.008 | mm | 0.244 | printed | Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 1 | mm | 0.03 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table ends at the image, 1 mm behind the last plate; the calculated image lies there at all
  three positions.
- The patent prints r13 = 42.113. This is a misprint for -42.113: only then all three focal lengths
  (5.876, 15.914 and 60.984) and the image distance follow.
- The patent prints A4 = -6.76701e-3 for surface 19. This is a misprint for e-5: with it the blur
  over the field is below 0.002, with e-3 more than 0.5 and with e-4 more than 0.04.
- The table was read by an AI from the text of the patent and traced before it was taken.
