# Wide-angle zoom lens for a compact camera, 7 elements, 28.97 to 77.19 mm, f/5.79 to 9.73

- lens: US6510009B2/embodiment-9
- source: US6510009B2
- example: Numerical data 9, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 77.19
- f_number: 5.79 to 9.73
- half_field_deg: 37.14 to 15.78
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a compact 35 mm film camera, with a positive group in front and a
negative one behind. 7 elements, 1 aspheric surface. The first element is hollow on both sides,
which gives a field of more than 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 28.97 | 5.79 | 37.14 | 14.3 | 5.77 |
| 2 | 54.43 | 8.73 | 21.91 | 5.46 | 32.15 |
| 3 | 77.19 | 9.73 | 15.78 | 2.5 | 55.73 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -17.0345 | 1.82 | 1.83400 / 37.16 | element 1 |
| 2 | -209.5024 | 0.3 | air |  |
| 3 | 45.0005 | 5.76 | 1.51633 / 64.14 | element 2 |
| 4 | -53.2072 | 1.09 | air |  |
| 5 | -103.7045 | 2.3 | 1.52542 / 55.78 | element 3, asphere |
| 6 | -54.9617 | 0.5 | air |  |
| 7 | 26.1908 | 4.1 | 1.48749 / 70.23 | element 4 |
| 8 | -17.0214 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -70.181 | 2.8 | 1.51633 / 64.14 | element 5 |
| 11 | -23.6668 | 0.35 | air |  |
| 12 | -51.3343 | 1.4 | 1.53172 / 48.84 | element 6 |
| 13 | -220.2378 | 4.42 | air |  |
| 14 | -13.8417 | 1.72 | 1.71300 / 53.87 | element 7 |
| 15 | -491.4345 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -7.2377E-05 | -4.4771E-07 | -1.6741E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.1159 | printed | lens table of Numerical data 9 in text.md |
| f_2 | focal length | position 2 | 54.43 | mm | 0.2177 | printed | lens table of Numerical data 9 in text.md |
| f_3 | focal length | position 3 | 77.19 | mm | 0.3088 | printed | lens table of Numerical data 9 in text.md |
| bf_1 | back focal distance | position 1 | 5.77 | mm | 0.02 | printed | lens table of Numerical data 9 in text.md |
| bf_2 | back focal distance | position 2 | 32.15 | mm | 0.032 | printed | lens table of Numerical data 9 in text.md |
| bf_3 | back focal distance | position 3 | 55.73 | mm | 0.056 | printed | lens table of Numerical data 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 51.3343 for the radius of surface 12. The minus sign is lost: with -51.3343 all
  focal lengths and image distances agree with the printed ones.
- The table was read by an AI from the text of the patent and traced before it was taken.
