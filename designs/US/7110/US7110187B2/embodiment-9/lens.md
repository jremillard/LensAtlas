# Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.65 to 6.18

- lens: US7110187B2/embodiment-9
- source: US7110187B2
- example: Embodiment 9 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 29.4
- f_number: 2.65 to 6.18
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus using
the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.12 to 29.4 mm at f/2.65
to 6.18. The table gives 3 positions.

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
| 1 | 6.12 | 2.65 | 25.05 | 2.84 | 1.55 | 0.9995803 |
| 2 | 16 | 4.12 | 6.31 | 11.77 | 3.35 | 1.010688 |
| 3 | 29.4 | 6.18 | 1.2 | 26.68 | 5.09 | 1.001172 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -62.1415 | 1.2 | 1.768 / 49.24 | element 1 |
| 2 | 7.5461 | 2.5 | air | asphere |
| 3 | 14.4687 | 2.1342 | 1.84666 / 23.78 | element 2 |
| 4 | 45.8608 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 13.3314 | 1.794 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -98.1277 | 0.1 | air | asphere |
| 8 | 6.7335 | 2.45 | 1.48749 / 70.23 | element 4 |
| 9 | 27.024 | 3.1 | 1.84666 / 23.78 | element 5 |
| 10 | 5.2131 | 3 | air |  |
| 11 | 9.5989 | 2.9 | 1.8061 / 40.73 | element 6 |
| 12 | 16.283 | d12 | air | asphere |
| 13 | 26.0807 | 2.0003 | 1.58313 / 59.46 | element 7, asphere |
| 14 | -46.0797 | d14 | air | asphere |
| 15 | infinity | 0.95 | 1.54771 / 62.84 | plate |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.21 | -2.0591E-04 | 2.8062E-07 | -7.7952E-08 | 4.6987E-10 |
| 6 | -14.9562 | 9.9172E-04 | -2.3288E-05 | 1.0086E-06 | 1.1548E-08 |
| 7 | -0.1019 | 3.0519E-04 | 4.6409E-06 | -4.5398E-08 | 4.4918E-08 |
| 12 | 0 | 7.7905E-05 | 1.3463E-05 | -1.1244E-06 | 4.2406E-08 |
| 13 | 0 | -1.4391E-03 | 6.689E-05 | -6.2325E-07 | 9.6776E-09 |
| 14 | 0 | -1.7633E-03 | 9.7837E-05 | -2.0179E-06 | 4.4536E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A8 of surface 7 is printed with a positive sign; the negative sign is used, as in embodiment 8:
  with it light on the axis comes together, with the printed one it misses by up to 2 mm at the
  telephoto end.
- The table was read by an AI from the text of the patent and traced before it was taken.
