# Zoom lens, 13 elements, 6.116 to 72.54 mm, f/2.93 to 2.93

- lens: US7139130B2/example-2
- source: US7139130B2
- example: Numerical example 2, tables 7 to 9 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.116 to 72.54
- f_number: 2.93 to 2.93
- half_field_deg: 31.439 to 2.803
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens, and optical
apparatus using the same". It has 13 elements and 4 aspheric surfaces. The focal length is 6.116 to
72.54 mm at f/2.93 to 2.93, with a half field of 31.439 to 2.803 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.116 | 2.93 | 31.439 | 0.7 | 35.55 | 10.433 | 2 | 3.855054 |
| 2 | 33.797 | 2.96 | 6.011 | 27.525 | 8.725 | 4.848 | 7.585 | 3.853214 |
| 3 | 72.54 | 2.93 | 2.803 | 34.15 | 2.1 | 8.827 | 3.606 | 3.853416 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.665 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 41.431 | 7.8 | 1.497 / 81.6 | element 2 |
| 3 | -184.655 | 0.15 | air |  |
| 4 | 34.07 | 4.7 | 1.7725 / 49.6 | element 3 |
| 5 | 78.443 | d5 | air |  |
| 6 | 78.443 | 0.7 | 1.835 / 42.7 | element 4 |
| 7 | 7.847 | 4.8 | air |  |
| 8 | -29 | 0.7 | 1.6968 / 55.5 | element 5 |
| 9 | -500 | 0.26 | air |  |
| 10 | 33.591 | 2.8 | 1.84666 / 23.8 | element 6 |
| 11 | -27.471 | 1.25 | 1.60602 / 57.5 | element 7 |
| 12 | 43 | d12 | air | asphere |
| 13 | infinity | 1.7 | air | stop |
| 14 | 15.058 | 2.45 | 1.60602 / 57.5 | element 8, asphere |
| 15 | -26.12 | 4.56 | air | asphere |
| 16 | 16.877 | 1.8 | 1.60311 / 60.7 | element 9 |
| 17 | -700 | 0.7 | 1.84666 / 23.8 | element 10 |
| 18 | 10.369 | d18 | air |  |
| 19 | 14.915 | 2.45 | 1.6968 / 55.5 | element 11 |
| 20 | -38.607 | 1.2 | 1.835 / 42.7 | element 12 |
| 21 | 300 | 2 | 1.5145 / 63.1 | element 13 |
| 22 | -50 | d22 | air | asphere |
| 23 | infinity | 2.7 | 1.51633 / 64 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 12 | 0 | -8.78519E-05 | 1.48139E-07 | -4.51864E-08 | 1.45708E-09 | -2.61614E-11 | 1.0026E-13 | 1.38543E-15 |
| 14 | -0.1137 | -1.30463E-04 | -5.48389E-06 | 1.8619E-07 | -1.10861E-08 | 6.34762E-11 | 1.75315E-12 | -8.89225E-14 |
| 15 | -33.4907 | -2.95315E-04 | -1.4721E-07 | 2.98028E-08 | -6.2715E-09 | 0 | 0 | 0 |
| 22 | 0 | 8.17119E-05 | -1.21594E-06 | 2.57351E-08 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.116 | mm | 0.0245 | printed | Numerical example 2, tables 7 to 9 in text.md |
| f_2 | focal length | position 2 | 33.797 | mm | 0.135 | printed | Numerical example 2, tables 7 to 9 in text.md |
| f_3 | focal length | position 3 | 72.54 | mm | 0.29 | printed | Numerical example 2, tables 7 to 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
