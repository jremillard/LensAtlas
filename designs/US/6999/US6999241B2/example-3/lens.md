# Zoom lens, 13 elements, 4.69 to 55.731 mm, f/2.84 to 2.829

- lens: US6999241B2/example-3
- source: US6999241B2
- example: Example 3, 7 table 7 and the next two tables in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.69 to 55.731
- f_number: 2.84 to 2.829
- half_field_deg: 32.173 to 2.861
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens, and video camera
and digital still camera using the zoom lens". It has 13 elements and 3 aspheric surfaces. The focal
length is 4.69 to 55.731 mm at f/2.84 to 2.829, with a half field of 32.173 to 2.861 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d19 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.69 | 2.84 | 32.173 | 0.7 | 27.5 | 7.5 | 2 | 2.299667 |
| 2 | 24.135 | 2.863 | 6.621 | 20.733 | 7.467 | 3.846 | 5.654 | 2.299723 |
| 3 | 55.731 | 2.829 | 2.861 | 26.5 | 1.7 | 7.441 | 2.059 | 2.301615 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.825 | 1.3 | 1.84666 / 23.9 | element 1 |
| 2 | 30.271 | 5.45 | 1.48749 / 70.4 | element 2 |
| 3 | -215.251 | 0.15 | air |  |
| 4 | 26.919 | 3.8 | 1.7725 / 49.6 | element 3 |
| 5 | 77.73 | d5 | air |  |
| 6 | 82.307 | 0.7 | 1.8061 / 33.3 | element 4 |
| 7 | 6.223 | 3.55 | air |  |
| 8 | -28.392 | 0.7 | 1.6968 / 55.6 | element 5 |
| 9 | 64.541 | 0.24 | air |  |
| 10 | 22.584 | 2.09 | 1.84666 / 23.9 | element 6 |
| 11 | -16.043 | 1 | 1.66547 / 55.2 | element 7 |
| 12 | 40.111 | d12 | air | asphere |
| 13 | infinity | 1.6 | air | stop |
| 14 | 8.141 | 1.72 | 1.60602 / 57.5 | element 8, asphere |
| 15 | -72.295 | 2.32 | air |  |
| 16 | 30.187 | 0.7 | 1.71736 / 29.5 | element 9 |
| 17 | 6.982 | 0.6 | air |  |
| 18 | 13.467 | 1.58 | 1.51823 / 59 | element 10 |
| 19 | 80.263 | d19 | air |  |
| 20 | 9.087 | 1.7 | 1.834 / 37.3 | element 11 |
| 21 | 2324.588 | 0.2 | air |  |
| 22 | -308.441 | 0.7 | 1.84666 / 23.9 | element 12 |
| 23 | 8.284 | 0.45 | air |  |
| 24 | 10.33 | 1.82 | 1.60602 / 57.5 | element 13 |
| 25 | -122.862 | d25 | air | asphere |
| 26 | infinity | 3.3 | 1.51633 / 64.1 | plate |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -24.0539 | -9.44918E-05 | -1.74618E-06 | -2.30285E-08 | -5.5099E-10 |
| 14 | -0.0339446 | -1.83964E-04 | 7.45147E-07 | -1.53778E-07 | 3.37757E-09 |
| 25 | 0.294679 | 1.44338E-04 | 1.40336E-06 | -1.25465E-07 | 3.72879E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.69 | mm | 0.0188 | printed | Example 3, 7 table 7 and the next two tables in text.md |
| f_2 | focal length | position 2 | 24.135 | mm | 0.0965 | printed | Example 3, 7 table 7 and the next two tables in text.md |
| f_3 | focal length | position 3 | 55.731 | mm | 0.223 | printed | Example 3, 7 table 7 and the next two tables in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 23 is printed as 8.254; 8.284 is used: with this one digit the focal lengths
  of all three positions, and a constant image distance (within 0.002 mm) fit.
- A4 of surface 25 is printed as -1.44338E-04; the positive sign is used: with it light on the axis
  at full aperture comes together at all three positions (0.04 mm) as in the other examples, with
  the printed sign it misses by up to 0.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
