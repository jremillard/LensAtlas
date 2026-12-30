# Zoom lens for a 35 mm camera, 7 elements, 41.56 to 71 mm, f/3.6 to 4.6

- lens: US4726666A/embodiment-5
- source: US4726666A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.56 to 71
- f_number: 3.6 to 4.6
- half_field_deg: 28.5 to 16.7
- wavelength_um: 0.5876
- reading: AI

## Description

A standard zoom lens for a 35 mm camera with two groups, a negative one in front and a positive one
behind. The last lens is thin and has two aspheric faces. 7 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d14 |
|---|---|---|---|---|---|
| 1 | 41.56 | 3.6 | 28.5 | 27.1 | 39.89 |
| 2 | 53.88 | not given | not given | 12.7 | 46.63 |
| 3 | 71 | 4.6 | 16.7 | 1 | 55.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1976.553 | 1.6 | 1.71700 / 47.9 | element 1 |
| 2 | 24.44 | 5.01 | air |  |
| 3 | 28.903 | 3.5 | 1.71736 / 29.5 | element 2 |
| 4 | 59.106 | d4 | air |  |
| 5 | 27.119 | 3 | 1.60311 / 60.7 | element 3 |
| 6 | -235.468 | 0.2 | air |  |
| 7 | 21.552 | 3 | 1.60311 / 60.7 | element 4 |
| 8 | 80.994 | 3 | air |  |
| 9 | -355.423 | 6.52 | 1.80518 / 25.4 | element 5 |
| 10 | 15.666 | 3.23 | air |  |
| 11 | 31.075 | 2.5 | 1.67270 / 32.1 | element 6 |
| 12 | -52.591 | 0.46 | air |  |
| 13 | -33.592 | 1 | 1.67003 / 47.3 | element 7, asphere |
| 14 | -74.622 | d14 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 13 | -50.3475 | -3.35976E-05 | 1.39115E-06 | 3.54187E-07 | 1.51775E-08 | -3.00018E-09 | -7.35689E-10 | -8.81076E-11 | 4.96835E-12 | 1.03E-12 |
| 14 | -321.565 | 3.77064E-05 | 1.8847E-06 | -1.51047E-07 | -2.8071E-08 | -1.84619E-09 | -1.63467E-11 | 6.37356E-12 | -2.69814E-12 | 4.22031E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.56 | mm | 0.1662 | printed | table of embodiment 5 in text.md |
| f_2 | focal length | position 2 | 53.88 | mm | 0.2155 | printed | table of embodiment 5 in text.md |
| f_3 | focal length | position 3 | 71 | mm | 0.284 | printed | table of embodiment 5 in text.md |
| bf_1 | back focal distance | position 1 | 39.89 | mm | 0.12 | printed | table of embodiment 5 in text.md |
| bf_2 | back focal distance | position 2 | 46.63 | mm | 0.14 | printed | table of embodiment 5 in text.md |
| bf_3 | back focal distance | position 3 | 55.99 | mm | 0.168 | printed | table of embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric surface 13 is headed "15" in the list of terms, but the lens has only 14 surfaces. On
  surface 13 the lens is sharp, and the printed difference between both aspheres and their spheres
  follows.
- The aspheric terms have the exponents 4 to 12, odd ones among them, as printed.
- The printed focal lengths of the two groups, -69.16 and 37.82 mm, follow from the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
