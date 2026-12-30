# Zoom lens, 14 elements, 11.261 to 31.782 mm, f/1.751 to 2.806

- lens: US11487092B2/table-6
- source: US11487092B2
- example: TABLE-US-00006 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 11.261 to 31.782
- f_number: 1.751 to 2.806
- half_field_deg: 51.533 to 17.256
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and imaging device". It has 14 elements
and 2 aspheric surfaces. The focal length is 11.261 to 31.782 mm at f/1.751 to 2.806, with a half
field of 51.533 to 17.256 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d2 | d7 | d12 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 11.261 | 1.751 | 51.533 | infinity | 1.494 | 16.132 | 13.682 | 0.95 |
| 2 | 18.504 | 2.139 | 30.001 | infinity | 11.435 | 6.191 | 8.759 | 5.873 |
| 3 | 31.782 | 2.806 | 17.256 | infinity | 15.728 | 1.898 | 0.9 | 13.732 |
| 4 | not given | not given | not given | 800 | 1.231 | 16.395 | 13.682 | 0.95 |
| 5 | not given | not given | not given | 1000 | 11.192 | 6.434 | 8.759 | 5.873 |
| 6 | not given | not given | not given | 1500 | 15.565 | 2.061 | 0.9 | 13.732 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.675 | 3.434 | 1.7725 / 49.62 | element 1 |
| 2 | 309.707 | d2 | air |  |
| 3 | 100.999 | 0.8 | 1.8707 / 40.73 | element 2 |
| 4 | 18.364 | 7.328 | air |  |
| 5 | -28.194 | 0.8 | 1.6400 / 60.08 | element 3 |
| 6 | 31.328 | 1.997 | 1.9861 / 16.48 | element 4 |
| 7 | 57.231 | d7 | air |  |
| 8 | 47.655 | 2.237 | 2.0010 / 29.13 | element 5 |
| 9 | -54.877 | 0.6 | 1.9037 / 31.31 | element 6 |
| 10 | 232.960 | 1.331 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | infinity | d12 | air |  |
| 13 | 16.500 | 4.958 | 1.5350 / 55.71 | element 7, asphere |
| 14 | -74.761 | 2.924 | air | asphere |
| 15 | 27.340 | 0.8 | 2.0509 / 26.94 | element 8 |
| 16 | 12.500 | 6.208 | 1.5503 / 75.50 | element 9 |
| 17 | -26.321 | d17 | air |  |
| 18 | -75.493 | 0.8 | 1.8467 / 23.78 | element 10 |
| 19 | 20.395 | 5.48 | air |  |
| 20 | 87.677 | 3.326 | 1.5503 / 75.50 | element 11 |
| 21 | -38.575 | 0.133 | air |  |
| 22 | 40.026 | 7.383 | 1.8081 / 22.76 | element 12 |
| 23 | -18.925 | 0.8 | 1.4875 / 70.44 | element 13 |
| 24 | 951.095 | 3.463 | air |  |
| 25 | -23.232 | 0.8 | 1.8467 / 23.78 | element 14 |
| 26 | -110.581 | 5.3 | air |  |
| 27 | infinity | 1.2 | 1.5163 / 64.14 | prism, filter or cover glass |
| 28 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -1.8763E-05 | -3.4122E-08 | 1.5077E-09 | -1.3021E-11 |
| 14 | 0 | 4.4057E-05 | -4.3664E-08 | 1.4976E-09 | -1.37E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.261 | mm | 0.045 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.00614 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 18.504 | mm | 0.074 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.0173 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 31.782 | mm | 0.127 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.0669 | printed | TABLE-US-00006 or the text next to it |
| bf_4 | paraxial image distance from the last surface | position 4, object at 800 mm | 0.6 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| bf_5 | paraxial image distance from the last surface | position 5, object at 1000 mm | 0.6 | mm | 0.0368 | printed | TABLE-US-00006 or the text next to it |
| bf_6 | paraxial image distance from the last surface | position 6, object at 1500 mm | 0.6 | mm | 0.0204 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The settings for a near object are printed too: focal length, F-number and field are not printed
  for them.
