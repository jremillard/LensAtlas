# Projection zoom lens, 13 elements, 28.82 to 34.44 mm, f/1.8 to 2.1

- lens: US7151636B2/embodiment-1
- source: US7151636B2
- example: Numerical embodiment 1 in text.md
- type: projection zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.82 to 34.44
- f_number: 1.8 to 2.1
- half_field_deg: 23.45 to 19.95
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon Kabushiki Kaisha from the patent "Optical system". It has 13
elements and 1 aspheric surface. The focal length is 28.82 to 34.44 mm at f/1.8 to 2.1, with a half
field of 23.45 to 19.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.82 | 1.8 | 23.45 | 4.27 | 11.15 | 1.85 | 11.74 | 0.5 | 6.012555 |
| 2 | 31.32 | not given | not given | 3.07 | 10.85 | 4.76 | 8.55 | 2.29 | 6.011981 |
| 3 | 34.44 | 2.1 | 19.95 | 1.75 | 8.44 | 8.77 | 6 | 4.55 | 6.016966 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 479.991 | 2.39 | 1.77534 / 50.2 | element 1 |
| 2 | -174.256 | 0.15 | air |  |
| 3 | 113.827 | 1.5 | 1.78 / 50 | element 2 |
| 4 | 28.536 | 4.08 | air |  |
| 5 | -142.555 | 1.5 | 1.83417 / 37 | element 3 |
| 6 | 54.349 | d6 | air |  |
| 7 | 250.553 | 3.4 | 1.77562 / 50.2 | element 4 |
| 8 | -52.927 | 0.29 | air |  |
| 9 | 36.084 | 1.5 | 1.487 / 70.4 | element 5 |
| 10 | 17.823 | 4.71 | 1.73822 / 39.4 | element 6 |
| 11 | 71.782 | d11 | air |  |
| 12 | infinity | 0 | air |  |
| 13 | 47.077 | 2.43 | 1.49198 / 69.8 | element 7 |
| 14 | -259.854 | d14 | air | stop |
| 15 | -83.027 | 1.5 | 1.54337 / 65.1 | element 8 |
| 16 | 36.053 | d16 | air |  |
| 17 | -13.389 | 1.5 | 1.85 / 23 | element 9 |
| 18 | -47.648 | 4.77 | 1.76938 / 50.5 | element 10 |
| 19 | -18.838 | 0.15 | air |  |
| 20 | -345.897 | 4.4 | 1.78 / 50 | element 11 |
| 21 | -37.216 | d21 | air |  |
| 22 | 84.335 | 0.01 | 1.5716 / 13.5 | element 12, asphere |
| 23 | 66.832 | 4.81 | 1.78 / 50 | element 13 |
| 24 | -96.327 | 1.82 | air |  |
| 25 | infinity | 41.5 | 1.62299 / 58.2 | plate |
| 26 | infinity | 2.6 | 1.51633 / 64.1 | plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | -7.027492 | -1.183492E-06 | 2.606798E-10 | -5.197561E-12 | 6.728677E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.82 | mm | 0.115 | printed | Numerical embodiment 1 in text.md |
| f_2 | focal length | position 2 | 31.32 | mm | 0.125 | printed | Numerical embodiment 1 in text.md |
| f_3 | focal length | position 3 | 34.44 | mm | 0.138 | printed | Numerical embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The layers of index 1.57 to 1.60 with an Abbe number near 13 are a resin with tiny ITO particles
  (indium tin oxide), which corrects the color.
- The table was read by an AI from the text of the patent and traced before it was taken.
