# Zoom lens, 10 elements, 4.427 to 20.339 mm, f/3.49 to 4.53

- lens: US7095564B2/embodiment-2
- source: US7095564B2
- example: Embodiment 2, tables 3 and 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.427 to 20.339
- f_number: 3.49 to 4.53
- half_field_deg: 39.53 to 9.58
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, lens unit, camera and portable
information terminal device". It has 10 elements and 3 aspheric surfaces. The focal length is 4.427
to 20.339 mm at f/3.49 to 4.53, with a half field of 39.53 to 9.58 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d11 | d12 | d19 | d21 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.427 | 1 | 8.857 | 6.436 | 7.216 | 0.7995888 | 3.49 | 39.53 |
| 2 | 9.488 | 6.885 | 3.532 | 3.449 | 10.186 | 0.8004823 | not given | not given |
| 3 | 20.339 | 14.591 | 1.735 | 1 | 12.605 | 0.7998345 | 4.53 | 9.58 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.44 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 18.209 | 2.76 | 1.60311 / 60.69 | element 2 |
| 3 | 59.659 | 0.1 | air |  |
| 4 | 22.436 | 2.14 | 1.835 / 42.98 | element 3 |
| 5 | 76.003 | d5 | air |  |
| 6 | 39.87 | 0.85 | 1.835 / 42.98 | element 4, asphere |
| 7 | 4.581 | 2.17 | air |  |
| 8 | -19.304 | 0.8 | 1.835 / 42.98 | element 5 |
| 9 | 10.304 | 0.43 | air |  |
| 10 | 9.37 | 1.96 | 1.80518 / 25.46 | element 6 |
| 11 | -30.846 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 5.898 | 2.72 | 1.58913 / 61.25 | element 7, asphere |
| 14 | -26.842 | 0.22 | air |  |
| 15 | 17.449 | 1.91 | 1.48749 / 70.44 | element 8 |
| 16 | -11.553 | 0.8 | 1.8061 / 33.27 | element 9 |
| 17 | 5.241 | 0.22 | air |  |
| 18 | 6.038 | 2.2 | 1.58913 / 61.25 | element 10 |
| 19 | -16.584 | d19 | air | asphere |
| 20 | infinity | 0.9 | 1.5168 / 64.2 | plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.30534E-04 | -2.8807E-06 | 5.2741E-08 | -6.2112E-10 |
| 13 | 0 | -4.32322E-04 | -6.99562E-06 | 1.41453E-07 | -1.61459E-08 |
| 19 | 0 | 8.57178E-04 | 1.44663E-05 | 7.86658E-07 | 5.51649E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.427 | mm | 0.0177 | printed | Embodiment 2, tables 3 and 4 in text.md |
| f_2 | focal length | position 2 | 9.488 | mm | 0.038 | printed | Embodiment 2, tables 3 and 4 in text.md |
| f_3 | focal length | position 3 | 20.339 | mm | 0.0814 | printed | Embodiment 2, tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
