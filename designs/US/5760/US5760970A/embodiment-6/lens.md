# Zoom lens, 9 elements, 39.13 to 116.436 mm, f/4.8 to 10

- lens: US5760970A/embodiment-6
- source: US5760970A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.13 to 116.436
- f_number: 4.8 to 10
- half_field_deg: 28.4 to 10.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens of high magnification". It has 9
elements and 3 aspheric surfaces. The focal length is 39.13 to 116.436 mm at f/4.8 to 10, with a
half field of 28.4 to 10.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.13 | 4.8 | 28.4 | 1.508 | 14.885 | 9 |
| 2 | 67.975 | 6.9 | 17.7 | 12.455 | 6.409 | 31.675 |
| 3 | 116.436 | 10 | 10.6 | 20.818 | 0.9 | 67.9 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.513 | 4.7 | 1.84666 / 23.83 | element 1 |
| 2 | 15.959 | 0.33 | air |  |
| 3 | 13.433 | 0.2 | 1.52725 / 42.3 | element 2, asphere |
| 4 | 13.66 | 3.469 | 1.53172 / 48.84 | element 3 |
| 5 | 27.645 | d5 | air |  |
| 6 | infinity | 3.214 | air | stop |
| 7 | -8.802 | 1.854 | 1.834 / 37.34 | element 4 |
| 8 | -13.425 | 0.1 | air |  |
| 9 | 58.657 | 3.249 | 1.48749 / 70.44 | element 5 |
| 10 | -11.091 | 0.2 | 1.52725 / 42.3 | element 6 |
| 11 | -10.639 | d11 | air | asphere |
| 12 | -55.653 | 3.517 | 1.68893 / 31.16 | element 7 |
| 13 | -22.106 | 0.412 | 1.52725 / 42.3 | element 8 |
| 14 | -29.367 | 1.948 | air | asphere |
| 15 | -14.842 | 1.6 | 1.6935 / 53.34 | element 9 |
| 16 | 426.223 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.1653 | -3.07273E-07 | -1.01476E-08 | 4.55814E-11 | -2.97622E-13 |
| 11 | -0.37757 | 5.55609E-05 | 3.29589E-07 | -1.15953E-08 | 1.85556E-10 |
| 14 | -0.76779 | -6.48243E-05 | 7.1368E-08 | -8.47616E-10 | -4.51241E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.13 | mm | 0.157 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9 | mm | 0.23478 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 67.975 | mm | 0.272 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.675 | mm | 0.40785 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 116.436 | mm | 0.466 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.9 | mm | 0.698616 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The elements numbered 2', 4' and 5' in the patent are thin resin layers on the glass lenses. They
  count as elements here.
- The printed focal lengths of the first two groups also follow: f_1 / f_T = 1.148 and f_2 / f_W =
  0.733.
- The table was read by an AI from the text of the patent and traced before it was taken.
