# Zoom lens for a video camera, 11 elements, 3.5 to 40.69 mm, f/1.81 to 1.92

- lens: US5548445A/table-1
- source: US5548445A
- example: Table 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.5 to 40.69
- f_number: 1.81 to 1.92
- half_field_deg: 34.95 to 2.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements
and 1 aspheric surface. The focal length is 3.5 to 40.69 mm at f/1.81 to 1.92, with a half field of
34.95 to 2.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.5 | 1.81 | 34.95 | 0.338 | 17.663 | 5.462 | 0.103 | 3.630947 |
| 2 | 15.59 | 2.3 | not given | 11.588 | 6.413 | 0.658 | 4.906 | 3.540093 |
| 3 | 40.69 | 1.92 | 2.95 | 16.338 | 1.663 | 4.057 | 1.507 | 2.799888 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.2254 | 0.915 | 1.84666 / 23.8 | element 1 |
| 2 | 19.7125 | 5.524 | 1.63854 / 55.5 | element 2 |
| 3 | -421.9114 | 0.0675 | air |  |
| 4 | 20.7 | 2.3537 | 1.63854 / 55.5 | element 3 |
| 5 | 59.6572 | d5 | air |  |
| 6 | 74.0044 | 0.615 | 1.72 / 50.3 | element 4 |
| 7 | 5.8566 | 2.4975 | air |  |
| 8 | -9.5886 | 0.5925 | 1.72 / 50.3 | element 5 |
| 9 | 6.75 | 1.6575 | 1.80518 / 25.5 | element 6 |
| 10 | 965.4929 | d10 | air |  |
| 11 | infinity | 1.4325 | air | stop |
| 12 | 16.7048 | 3 | 1.58913 / 61.2 | element 7, asphere |
| 13 | -9.1967 | 0.3825 | air |  |
| 14 | -7.6293 | 1.0125 | 1.84666 / 23.8 | element 8 |
| 15 | -12.6911 | d15 | air |  |
| 16 | 38.3474 | 1.7175 | 1.62041 / 60.3 | element 9 |
| 17 | -21.1077 | d17 | air |  |
| 18 | 10.6083 | 0.8025 | 1.80518 / 25.5 | element 10 |
| 19 | 6.5606 | 0.6075 | air |  |
| 20 | 10.8495 | 2.415 | 1.51633 / 64.1 | element 11 |
| 21 | -19.9287 | 1 | air |  |
| 22 | infinity | 5 | 1.51633 / 64.1 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -4.7674274 | 5.7276796E-05 | -2.6450717E-07 | 5.86211E-09 | 3.1308519E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.5 | mm | 0.014 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 15.59 | mm | 0.0624 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 40.69 | mm | 0.163 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant is printed in the form 1+K; 1 is subtracted here.
- With an object at infinity the image moves toward the lens by about 0.8 mm at the longest focal
  length. With an object at about 2 m, which the patent does not mention, it stays in place within
  0.04 mm at all three positions. So the zoom distances were most likely calculated for such an
  object.
- The first zoom value of d10 is printed as 27.6630. Used here: 17.6630. The sum of d5 and d10 is
  then 18.001 at all positions, and the focal length fits.
- The table was read by an AI from the text of the patent and traced before it was taken.
