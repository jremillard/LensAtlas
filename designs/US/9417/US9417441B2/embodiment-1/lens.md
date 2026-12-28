# Zoom lens, 12 elements, 15.202 to 32.723 mm, f/2.05 to 2.76

- lens: US9417441B2/embodiment-1
- source: US9417441B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.202 to 32.723
- f_number: 2.05 to 2.76
- half_field_deg: 27.95 to 13.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection
optical system and projection apparatus". It has 12 elements and 4 aspheric surfaces. The focal
length is 15.202 to 32.723 mm at f/2.05 to 2.76, with a half field of 27.95 to 13.76 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d9 | d12 | d15 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.2017 | 2.0519 | 27.9526 | 23.8184 | 10.923 | 8.5716 | 10.1789 | 0.965 |
| 2 | 20.2492 | 2.25945 | 21.5514 | 11.2043 | 14.3314 | 12.273 | 6.2787 | 10.3695 |
| 3 | 32.7226 | 2.76113 | 13.7577 | 1 | 1.0029 | 18.5847 | 3.4138 | 30.4555 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.6044 | 1.2 | 1.54814 / 45.8 | element 1 |
| 2 | 18.0988 | 1.45 | air |  |
| 3 | 14.0157 | 2.6 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 10.8903 | 9.55 | air | asphere |
| 5 | -37.3282 | 1 | 1.48749 / 70.4 | element 3 |
| 6 | 37.3282 | 4.1 | 1.834 / 37.3 | element 4 |
| 7 | -168.7132 | d7 | air |  |
| 8 | 75.2324 | 2.7 | 1.48749 / 70.4 | element 5 |
| 9 | -75.2324 | d9 | air |  |
| 10 | 35.3446 | 4.1 | 1.72916 / 54.7 | element 6 |
| 11 | -77.9765 | 0.8 | 1.64769 / 33.8 | element 7 |
| 12 | 1182.4032 | d12 | air |  |
| 13 | infinity | 1.85 | air | stop |
| 14 | -41.1572 | 0.6 | 1.65412 / 39.7 | element 8 |
| 15 | 59.9721 | d15 | air |  |
| 16 | -20.9504 | 0.6 | 1.72047 / 34.7 | element 9 |
| 17 | 43.8463 | 4.8 | 1.53775 / 74.7 | element 10 |
| 18 | -24.7523 | 0.15 | air |  |
| 19 | 67.4436 | 4.96 | 1.4965 / 81.5 | element 11, asphere |
| 20 | -24.8632 | d20 | air | asphere |
| 21 | 34.0907 | 5.85 | 1.6779 / 50.7 | element 12 |
| 22 | -535.962 | 2.7181 | air |  |
| 23 | infinity | 14 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.65 | 1.5168 / 64.2 |  |
| 25 | infinity | 11.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.784882 | -4.04914E-05 | -2.71935E-08 | 3.62767E-10 | -1.17929E-12 | 0 | 0 |
| 4 | -0.604644 | -8.22178E-05 | -1.49789E-07 | 6.60797E-10 | -3.50928E-12 | 0 | 0 |
| 19 | 0 | -6.60041E-06 | -9.70801E-08 | 1.7177E-09 | -1.34824E-11 | -2.50893E-14 | 5.04447E-16 |
| 20 | 0 | 4.79045E-06 | -6.61736E-08 | 5.64223E-10 | 4.90637E-12 | -1.44009E-13 | 6.95154E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.2017 | mm | 0.0608 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 27.9526 deg, position 1 | 7.9 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 20.2492 | mm | 0.081 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 32.7226 | mm | 0.131 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
