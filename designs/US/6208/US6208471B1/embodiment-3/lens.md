# Zoom lens, 10 elements, 46 to 78 mm, f/4 to 6.7

- lens: US6208471B1/embodiment-3
- source: US6208471B1
- example: Embodiment 3, table 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 46 to 78
- f_number: 4 to 6.7
- half_field_deg: 36.3 to 24.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements and 1 aspheric surface. The focal length is 46 to 78 mm at f/4 to 6.7, with a half field of
36.3 to 24.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d14 | d20 |
|---|---|---|---|---|---|
| 1 | 46 | 4 | 36.3 | 13.45 | 17.68 |
| 2 | 55 | 4.7 | 32.1 | 9.3 | 28.51 |
| 3 | 78 | 6.7 | 24.1 | 3.05 | 56.18 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.229 | 2 | 1.58695 / 64.6 | element 1 |
| 2 | 18.75 | 5.07 | air |  |
| 3 | 100 | 3 | 1.49 / 69.8 | element 2 |
| 4 | -223.666 | 0.1 | air |  |
| 5 | 43.878 | 2.8 | 1.51434 / 65.9 | element 3 |
| 6 | 93.004 | 5.36 | air |  |
| 7 | 20.247 | 3.2 | 1.62195 / 49.2 | element 4 |
| 8 | 27.408 | 9.39 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 35.14 | 3.18 | 1.51633 / 64.1 | element 5 |
| 11 | -33.981 | 1.4 | 1.80518 / 25.4 | element 6 |
| 12 | 239.617 | 1 | air |  |
| 13 | 649 | 2.2 | 1.73077 / 40.5 | element 7 |
| 14 | -30.65 | d14 | air | asphere |
| 15 | -120.844 | 4.23 | 1.60188 / 38.2 | element 8 |
| 16 | -22.059 | 1.12 | air |  |
| 17 | -27.94 | 1.6 | 1.78 / 51.9 | element 9 |
| 18 | -72.435 | 4.53 | air |  |
| 19 | -18.321 | 2 | 1.7725 / 49.6 | element 10 |
| 20 | -93.983 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 1.267E-05 | 3.698E-08 | 1.141E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 46 | mm | 0.184 | printed | Embodiment 3, table 3, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 17.68 | mm | 0.276 | printed | Embodiment 3, table 3, in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Embodiment 3, table 3, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 28.51 | mm | 0.33 | printed | Embodiment 3, table 3, in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | Embodiment 3, table 3, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 56.18 | mm | 0.468 | printed | Embodiment 3, table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
