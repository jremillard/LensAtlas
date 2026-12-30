# Zoom lens, 12 elements, 28.8 to 103 mm, f/3.5 to 4.9

- lens: US5699198A/table-16
- source: US5699198A
- example: Table 16 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 103
- f_number: 3.5 to 4.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Internal focusing zoom lens system". It has 12
elements and 2 aspheric surfaces. The focal length is 28.8 to 103 mm at f/3.5 to 4.9. The table
gives 3 positions.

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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d12 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.5 | 2.014 | 14.581 | 6.093 | 43.415 |
| 2 | 50 | not given | 13.477 | 8.142 | 4.215 | 55.574 |
| 3 | 103 | 4.9 | 27.014 | 1.416 | 3.065 | 71.302 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150 | 1.6 | 1.86074 / 23 | element 1 |
| 2 | 65.193 | 7.5 | 1.5168 / 64.1 | element 2 |
| 3 | -201.063 | 0.1 | air |  |
| 4 | 38.552 | 4.7 | 1.67025 / 57.6 | element 3 |
| 5 | 92.468 | d5 | air |  |
| 6 | 50.334 | 1.5 | 1.74443 / 49.5 | element 4, asphere |
| 7 | 11.892 | 6 | air |  |
| 8 | -30.162 | 1.2 | 1.77279 / 49.4 | element 5 |
| 9 | 21.082 | 2.5 | 1.86074 / 23 | element 6 |
| 10 | 89.406 | 0.4 | air |  |
| 11 | 26.791 | 2.3 | 1.86074 / 23 | element 7 |
| 12 | 47.408 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 31.605 | 4 | 1.50137 / 56.5 | element 8 |
| 15 | -56.214 | 0.1 | air |  |
| 16 | 22.191 | 5 | 1.56384 / 60.8 | element 9 |
| 17 | -24.447 | 2 | 1.80384 / 33.9 | element 10 |
| 18 | 39.928 | 4.5 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 38.981 | 6 | 1.62041 / 60.3 | element 11 |
| 21 | -25.65 | 2.3 | air |  |
| 22 | -27.587 | 1.8 | 1.86994 / 39.8 | element 12, asphere |
| 23 | -93.762 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.355E-06 | -1.877E-08 | -5.232E-12 | -7.221E-14 |
| 22 | 0 | -2.159E-05 | -3.769E-08 | -1.285E-10 | 4.333E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Table 16 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 43.415 | mm | 0.1728 | printed | Table 16 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Table 16 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 55.574 | mm | 0.3 | printed | Table 16 in text.md |
| f_3 | focal length | position 3 | 103 | mm | 0.412 | printed | Table 16 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 71.302 | mm | 0.618 | printed | Table 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
