# Zoom lens for a compact camera, 7 elements, 39 to 136 mm, f/4.34 to 11.01

- lens: US6108137A/example-8
- source: US6108137A
- example: Example 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39 to 136
- f_number: 4.34 to 11.01
- half_field_deg: 27.885 to 8.885
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a compact camera, with three groups (positive, positive, negative) that all
move. 7 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.34 | 27.885 | 1.5 | 17.927 | 8.0829 |
| 2 | 70 | 6.76 | 16.57 | 12.1119 | 8.4813 | 30.8947 |
| 3 | 100 | 8.6 | 11.905 | 19.6406 | 4.1993 | 50.1885 |
| 4 | 136 | 11.01 | 8.885 | 23.378 | 1.3 | 74.3211 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.6598 | 1 | 1.80610 / 33.27 | element 1 |
| 2 | -59.9918 | 0.1 | air |  |
| 3 | 39.5881 | 2.3 | 1.48749 / 70.45 | element 2 |
| 4 | -49.8392 | d4 | air |  |
| 5 | infinity | 2.5 | air | stop |
| 6 | -13.1469 | 2 | 1.48749 / 70.45 | element 3 |
| 7 | 34.1057 | 0.1 | air |  |
| 8 | 14.5238 | 3 | 1.80450 / 39.63 | element 4 |
| 9 | 8.2641 | 3.2 | 1.60602 / 57.44 | element 5 |
| 10 | -14.8825 | d10 | air | asphere |
| 11 | -48.5641 | 2 | 1.82027 / 29.69 | element 6, asphere |
| 12 | -36.6651 | 3.8 | air |  |
| 13 | -14.9764 | 1 | 1.62041 / 60.35 | element 7 |
| 14 | 635.3229 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | -0.0788 | 6.0564E-05 | 4.7708E-08 | 4.1234E-09 | -3.9596E-10 |
| 11 | -10 | 1.7812E-05 | -6.2297E-08 | 6.9236E-10 | -7.0894E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Tables 8a to 8c in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Tables 8a to 8c in text.md |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | Tables 8a to 8c in text.md |
| f_4 | focal length | position 4 | 136 | mm | 0.544 | printed | Tables 8a to 8c in text.md |
| bf_1 | back focal distance | position 1 | 8.0829 | mm | 0.02 | printed | Tables 8a to 8c in text.md |
| bf_2 | back focal distance | position 2 | 30.8947 | mm | 0.031 | printed | Tables 8a to 8c in text.md |
| bf_3 | back focal distance | position 3 | 50.1885 | mm | 0.05 | printed | Tables 8a to 8c in text.md |
| bf_4 | back focal distance | position 4 | 74.3211 | mm | 0.074 | printed | Tables 8a to 8c in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The row of surface 6 is printed with the number 4.
- The table was read by an AI from the text of the patent and traced before it was taken.
