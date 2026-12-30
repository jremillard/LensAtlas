# Zoom lens, 12 elements, 11 to 24.5 mm, f/4.1

- lens: US7126758B2/embodiment-4
- source: US7126758B2
- example: Embodiment 4, table 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11 to 24.5
- f_number: 4.1
- half_field_deg: 62.995 to 41.475
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 12 elements and 3 aspheric surfaces. The focal length is 11 to 24.5 mm at
f/4.1, with a half field of 62.995 to 41.475 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 11 | 4.1 | 62.995 | 18.35 | 0.93 | 5.36 | 25.11 |
| 2 | 16.3 | 4.1 | not given | 10.1 | 3.82 | 3.01 | 29.97 |
| 3 | 24.5 | 4.1 | 41.475 | 4.62 | 6.69 | 0.1 | 39.16 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.2 | 1.58313 / 59.4 | element 1, asphere |
| 2 | 13.068 | 8.59 | air |  |
| 3 | -210.982 | 0.82 | 1.7725 / 49.6 | element 2, asphere |
| 4 | 16.1 | 1.32 | air |  |
| 5 | 17.33 | 2.8 | 1.84666 / 23.8 | element 3 |
| 6 | 39.818 | d6 | air |  |
| 7 | 28.494 | 0.76 | 1.72825 / 28.5 | element 4 |
| 8 | 11.76 | 3.37 | 1.51633 / 64.1 | element 5 |
| 9 | -84.046 | 0.09 | air |  |
| 10 | 21.652 | 2.2 | 1.6779 / 55.3 | element 6 |
| 11 | -56.28 | d11 | air |  |
| 12 | infinity | 0.68 | air | stop |
| 13 | -65.127 | 0.79 | 1.72 / 50.2 | element 7 |
| 14 | 60.786 | 1.08 | air |  |
| 15 | -37.432 | 0.63 | 1.6223 / 53.2 | element 8 |
| 16 | 16.834 | 1.64 | 1.80518 / 25.4 | element 9 |
| 17 | 168.8828 | d17 | air |  |
| 18 | 16.965 | 4.23 | 1.43875 / 95 | element 10 |
| 19 | -16.9 | 0.09 | air |  |
| 20 | -121.192 | 0.76 | 1.834 / 37.2 | element 11, asphere |
| 21 | 11.711 | 5.49 | 1.48749 / 70.2 | element 12 |
| 22 | -29.277 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 5.549E-05 | -1.895E-07 | 6.481E-10 | -1.285E-12 | 1.438E-15 |
| 3 | 0 | -3.006E-05 | 2.113E-07 | -1.741E-09 | 2.223E-12 | 0 |
| 20 | 0 | -7.174E-05 | -2.316E-07 | -4.487E-11 | -3.673E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11 | mm | 0.044 | printed | Embodiment 4, table 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 25.11 | mm | 0.15 | printed | Embodiment 4, table 4 in text.md |
| f_2 | focal length | position 2 | 16.3 | mm | 0.0652 | printed | Embodiment 4, table 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 29.97 | mm | 0.15 | printed | Embodiment 4, table 4 in text.md |
| f_3 | focal length | position 3 | 24.5 | mm | 0.098 | printed | Embodiment 4, table 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 39.16 | mm | 0.15 | printed | Embodiment 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the glasses one below the other, without a link to the surfaces: glass 1 stands
  beside surface 1, glass 2 beside surface 2 and so on. The place of each glass was found by trying
  all ways to put them, in the printed order, between the surfaces: only one way gives the printed
  focal lengths of all lens units, and with it the focal lengths of the whole lens and the image
  distances fit at all positions.
- The text says that a diffraction grating is formed on the first surface of the second part of lens
  unit 1. The table prints the phase coefficients of embodiment 3, digit for digit, for surface 4,
  which looks like a copying mistake, so the grating is left out. A grating of this strength has a
  focal length of about 10 m and changes the focal length of the lens by less than 0.2 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
