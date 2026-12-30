# Zoom lens, 12 elements, 12.3 to 23.3 mm

- lens: US8045275B2/table-1
- source: US8045275B2
- example: TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and image pickup device
having the same". It has 12 elements and 2 aspheric surfaces. The focal length is 12.3 to 23.3 mm.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | d10 | d21 |
|---|---|---|---|
| 1 | 12.3 | 21.94721 | 21.79509 |
| 2 | 16.5 | 10.89371 | 27.33571 |
| 3 | 23.3 | 1.4464 | 36.30622 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.27100 | 1.85 | 1.90366 / 31.32 | element 1 |
| 2 | 17.02300 | 0.05 | 1.51358 / 51.54 | element 2 |
| 3 | 13.44200 | 5.9 | air | asphere |
| 4 | 41.09900 | 1.5 | 1.83481 / 42.7200 | element 3 |
| 5 | 13.60000 | 5.77 | air |  |
| 6 | -110.00000 | 4.85 | 1.56732 / 42.84 | element 4 |
| 7 | -16.89800 | 1.2 | 1.80420 / 46.50 | element 5 |
| 8 | 96.83000 | 0.8 | air |  |
| 9 | 39.62400 | 4.74 | 1.68893 / 31.16 | element 6 |
| 10 | -39.62400 | d10 | air |  |
| 11 | 62.78900 | 2.22 | 1.71300 / 53.94 | element 7 |
| 12 | -113.00000 | 3.71354 | air |  |
| 13 | infinity | 1.89 | air | stop |
| 14 | 14.15300 | 5.8 | 1.51823 / 58.96 | element 8 |
| 15 | -43.75100 | 0.9 | 1.83481 / 42.72 | element 9 |
| 16 | 31.24000 | 4.32 | air |  |
| 17 | 16.57000 | 1 | 1.90366 / 31.32 | element 10 |
| 18 | 10.70000 | 6.2 | 1.49700 / 81.61 | element 11 |
| 19 | -19.00000 | 0.62 | air |  |
| 20 | -34.84000 | 1.2 | 1.80610 / 40.74 | element 12, asphere |
| 21 | 171.50000 | d21 | air |  |
| 22 | infinity | 2.79 | 1.51680 / 64.20 | prism, filter or cover glass |
| 23 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.25342E-05 | 4.82093E-09 | -3.47189E-10 | 2.8052E-13 |
| 20 | 1 | -7.74621E-05 | -1.96887E-07 | -1.62436E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.05 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.00615 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 16.5 | mm | 0.066 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.00825 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0117 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The patent prints other settings, for example for a near object, in a further table. They were not
  read.
