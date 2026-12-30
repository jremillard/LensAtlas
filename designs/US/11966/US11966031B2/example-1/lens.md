# Zoom lens, 7 elements, 8.01 to 17 mm, f/3.24 to 4.75

- lens: US11966031B2/example-1
- source: US11966031B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 8
- object: finite
- focal_length_mm: 8.01 to 17
- f_number: 3.24 to 4.75
- half_field_deg: 14.5 to 6.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, zoom imaging
apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length is
8.01 to 17 mm at f/3.24 to 4.75, with a half field of 14.5 to 6.6 degrees. The table gives 8
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d4 | d9 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 8.01 | 3.24 | 14.5 | infinity | 5.215 | 0.756 | 2.301 |
| 2 | 11.52 | 3.9 | 10 | infinity | 3.107 | 1.599 | 3.567 |
| 3 | 12.76 | 4.1 | 9 | infinity | 2.566 | 2.169 | 3.537 |
| 4 | 13.71 | 4.25 | 8.4 | infinity | 2.197 | 2.69 | 3.385 |
| 5 | 17.4 | 4.74 | 6.6 | infinity | 1.011 | 5.637 | 1.625 |
| 6 | 7.98 | 3.25 | 14.5 | 800 | 5.215 | 0.849 | 2.208 |
| 7 | 12.64 | 4.12 | 9 | 800 | 2.566 | 2.379 | 3.327 |
| 8 | 17 | 4.75 | 6.6 | 800 | 1.011 | 6.141 | 1.121 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.900 | 1.525 | 1.669 / 19.5 | element 1, asphere |
| 2 | -32.134 | 0.387 | air | asphere |
| 3 | 3.834 | 0.543 | 1.570 / 38.7 | element 2, asphere |
| 4 | 1.459 | d4 | air | asphere |
| 5 | infinity | -0.287 | air | stop |
| 6 | 3.271 | 1.499 | 1.534 / 55.9 | element 3, asphere |
| 7 | -3.726 | 0.075 | air | asphere |
| 8 | -3.253 | 0.937 | 1.686 / 18.4 | element 4, asphere |
| 9 | -6.764 | d9 | air | asphere |
| 10 | -11.354 | 0.895 | 1.639 / 23.5 | element 5, asphere |
| 11 | 5.982 | 0.035 | air | asphere |
| 12 | 3.835 | 0.949 | 1.686 / 18.4 | element 6, asphere |
| 13 | 10.489 | d13 | air | asphere |
| 14 | -20.965 | 0.745 | 1.686 / 18.4 | element 7, asphere |
| 15 | -11.979 | 1 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 | prism, filter or cover glass |
| 17 | infinity | 4.213 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.9483E-03 | -9.4555E-04 | 3.7054E-04 | -7.1785E-05 | 7.168E-06 | -1.2294E-07 | -7.6234E-09 |
| 2 | 0 | 1.7953E-03 | 5.8296E-03 | -3.6874E-03 | 2.0222E-03 | -7.244E-04 | 1.3611E-04 | -9.6556E-06 |
| 3 | -0.046668 | -1.3602E-01 | 4.9459E-02 | -5.9319E-03 | -3.7202E-03 | 1.8177E-03 | -3.0993E-04 | 1.8823E-05 |
| 4 | -2.4495 | -1.1434E-01 | 7.0699E-02 | -2.704E-02 | 5.6055E-03 | -3.3298E-04 | -6.8465E-05 | 8.6553E-06 |
| 6 | -0.038198 | -3.7158E-04 | -2.99E-04 | 1.8867E-04 | -1.4603E-04 | 3.2116E-05 | -3.0296E-06 | -4.1621E-07 |
| 7 | 0.04219 | 2.8665E-02 | -1.0481E-02 | 3.7914E-03 | -1.6302E-04 | -2.7884E-04 | 5.9908E-05 | -3.4649E-06 |
| 8 | -0.040376 | 3.3217E-02 | -1.1393E-02 | 6.1341E-03 | -1.6078E-03 | 2.1273E-04 | -2.0221E-05 | 1.777E-06 |
| 9 | 1.6959 | 1.4047E-02 | -1.5531E-03 | 1.8586E-03 | -7.7938E-04 | 2.1338E-04 | -2.7371E-05 | 8.6966E-07 |
| 10 | -1.4509 | 2.1733E-02 | -1.4535E-02 | 1.133E-02 | -6.8359E-03 | 2.5539E-03 | -5.1877E-04 | 4.3569E-05 |
| 11 | -0.68884 | 9.3014E-02 | -1.2757E-01 | 1.0406E-01 | -5.0105E-02 | 1.3996E-02 | -2.0805E-03 | 1.2604E-04 |
| 12 | 0.085451 | 5.8099E-02 | -9.8391E-02 | 7.6846E-02 | -3.3557E-02 | 8.1904E-03 | -1.0032E-03 | 4.4617E-05 |
| 13 | 7.7944 | -6.1146E-03 | 5.5215E-03 | -9.5232E-03 | 8.0821E-03 | -3.4883E-03 | 7.5802E-04 | -6.5416E-05 |
| 14 | 28.375 | 7.5021E-03 | -6.8261E-04 | -4.9636E-04 | 2.2693E-04 | -2.5907E-05 | -4.1564E-06 | 7.6968E-07 |
| 15 | 3.6179 | 8.0667E-03 | -2.4163E-03 | 1.4824E-03 | -8.7766E-04 | 3.0322E-04 | -5.4214E-05 | 3.8366E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.01 | mm | 0.032 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.213 | mm | 0.00741 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.52 | mm | 0.0461 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.213 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 12.76 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4.213 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 13.71 | mm | 0.0548 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 4.213 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 17.4 | mm | 0.0696 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 4.213 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| f_6 | focal length | position 6 | 7.98 | mm | 0.0319 | printed | TABLE-US-00001 or the text next to it |
| bf_6 | paraxial image distance from the last surface | position 6, object at 800 mm | 4.213 | mm | 0.00943 | printed | TABLE-US-00001 or the text next to it |
| f_7 | focal length | position 7 | 12.64 | mm | 0.0506 | printed | TABLE-US-00001 or the text next to it |
| bf_7 | paraxial image distance from the last surface | position 7, object at 800 mm | 4.213 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| f_8 | focal length | position 8 | 17 | mm | 0.068 | printed | TABLE-US-00001 or the text next to it |
| bf_8 | paraxial image distance from the last surface | position 8, object at 800 mm | 4.213 | mm | 0.0135 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Positions 6 to 8 are for an object at 800 mm.
