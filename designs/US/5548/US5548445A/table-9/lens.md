# Zoom lens for a video camera, 11 elements, 4 to 43.67 mm, f/1.84 to 1.86

- lens: US5548445A/table-9
- source: US5548445A
- example: Table 9 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 43.67
- f_number: 1.84 to 1.86
- half_field_deg: 30.75 to 2.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 11 elements
and 1 aspheric surface. The focal length is 4 to 43.67 mm at f/1.84 to 1.86, with a half field of
30.75 to 2.75 degrees. The table gives 3 positions.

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
| 1 | 4 | 1.84 | 30.75 | 0.5 | 17 | 5.103 | 0.106 | 3.698099 |
| 2 | 17.03 | 2.31 | not given | 11 | 6.5 | 0.571 | 4.638 | 3.607932 |
| 3 | 43.67 | 1.86 | 2.75 | 15.5 | 2 | 4.72 | 0.489 | 2.860044 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.652 | 0.915 | 1.84666 / 23.8 | element 1 |
| 2 | 19.4208 | 6.0414 | 1.63854 / 55.5 | element 2 |
| 3 | -1248.3624 | 0.2 | air |  |
| 4 | 20.9805 | 3.6357 | 1.63854 / 55.5 | element 3 |
| 5 | 63.6048 | d5 | air |  |
| 6 | 80.1773 | 0.615 | 1.72 / 50.3 | element 4 |
| 7 | 6.1184 | 2.4975 | air |  |
| 8 | -10.0706 | 0.5925 | 1.72 / 50.3 | element 5 |
| 9 | 6.75 | 2 | 1.80518 / 25.5 | element 6 |
| 10 | 98.2335 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 15.4481 | 3 | 1.58913 / 61.2 | element 7, asphere |
| 13 | -9.6723 | 0.3825 | air |  |
| 14 | -8.1067 | 1.0125 | 1.84666 / 23.8 | element 8 |
| 15 | -12.8794 | d15 | air |  |
| 16 | 43.789 | 1.7175 | 1.62041 / 60.3 | element 9 |
| 17 | -21.5495 | d17 | air |  |
| 18 | 10.7743 | 0.8025 | 1.80518 / 25.5 | element 10 |
| 19 | 6.6873 | 0.6025 | air |  |
| 20 | 12.2002 | 2.415 | 1.51633 / 64.1 | element 11 |
| 21 | -19.2098 | 1 | air |  |
| 22 | infinity | 5 | 1.51633 / 64.1 | plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -4.7910103 | 2.218015E-05 | -2.6421953E-07 | 5.8634288E-09 | 3.1351325E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.016 | printed | Table 9 in text.md |
| f_2 | focal length | position 2 | 17.03 | mm | 0.0681 | printed | Table 9 in text.md |
| f_3 | focal length | position 3 | 43.67 | mm | 0.175 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant is printed in the form 1+K; 1 is subtracted here.
- With an object at infinity the image moves toward the lens by about 0.8 mm at the longest focal
  length. With an object at about 2 m, which the patent does not mention, it stays in place within
  0.04 mm at all three positions. So the zoom distances were most likely calculated for such an
  object.
- The table was read by an AI from the text of the patent and traced before it was taken.
