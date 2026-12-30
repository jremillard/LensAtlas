# Zoom lens, 7 elements, 3.33 to 9.31 mm, f/2.8 to 4.86

- lens: US7042651B2/embodiment-5
- source: US7042651B2
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.33 to 9.31
- f_number: 2.8 to 4.86
- half_field_deg: 35.075 to 11.69
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Vari-focal optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 3.33 to 9.31 mm at f/2.8 to 4.86, with a half field of
35.075 to 11.69 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d12 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.33 | 2.8 | 35.075 | 5.7 | 0.52 | 0.5 | 1.53 | 0.5157369 |
| 2 | 5.57 | 3.71 | 19.885 | 2.87 | 0.53 | 1.17 | 3.68 | 0.5442753 |
| 3 | 9.31 | 4.86 | 11.69 | 0.5 | 0.5 | 3.08 | 4.17 | 0.5711048 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.49 | 0.5 | 1.5891 / 61.1 | element 1, asphere |
| 2 | 3.37 | 0.75 | air |  |
| 3 | 6.7 | 0.87 | 1.7552 / 27.5 | element 2 |
| 4 | 46.83 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.33 | 1.45 | 1.4875 / 70.2 | element 3, asphere |
| 7 | -9.97 | d7 | air |  |
| 8 | 4.42 | 1.07 | 1.6204 / 60.3 | element 4 |
| 9 | -5.45 | 0.5 | 1.7282 / 28.5 | element 5 |
| 10 | 6.26 | d10 | air | asphere |
| 11 | -9.25 | 0.5 | 1.5182 / 58.9 | element 6 |
| 12 | 4.64 | d12 | air | asphere |
| 13 | 8.28 | 1.37 | 1.6485 / 53 | element 7 |
| 14 | -6.31 | 0.1 | air | asphere |
| 15 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.0544E-03 | -3.041E-04 | 1.3506E-05 |
| 4 | 0 | -3.2227E-05 | -1.2567E-04 | -8.9687E-06 |
| 6 | 0 | -1.438E-03 | -9.5797E-05 | -2.0801E-05 |
| 10 | 0 | 8.5253E-03 | 7.5797E-04 | 3.8118E-04 |
| 12 | 0 | 2.2048E-03 | -9.9656E-04 | 2.9107E-05 |
| 14 | 0 | 2.0807E-03 | -2.974E-06 | 1.0497E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.33 | mm | 0.006 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 5.57 | mm | 0.006 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 9.31 | mm | 0.006 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
