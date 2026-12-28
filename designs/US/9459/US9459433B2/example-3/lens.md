# Zoom lens, 17 elements, 40.8 to 147 mm, f/2.87 to 2.89

- lens: US9459433B2/example-3
- source: US9459433B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.8 to 147
- f_number: 2.87 to 2.89
- half_field_deg: 15.4 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and zoom lens apparatus using the
same". It has 17 elements and 4 aspheric surfaces. The focal length is 40.8 to 147 mm at f/2.87 to
2.89, with a half field of 15.4 to 4.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40.8 | 2.87 | 15.405 | 2.43384 | 52.93963 | 2.5 | 16.655 | 2.5945 |
| 2 | 77.27 | 2.88 | 7.975 | 29.86322 | 25.5103 | 4.34373 | 14.47684 | 2.92887 |
| 3 | 147 | 2.89 | 4.15 | 53.34817 | 2.02524 | 2.92989 | 16.4746 | 2.34509 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.664 | 2.6 | 1.7552 / 27.51 | element 1 |
| 2 | 82.0435 | 7.96 | 1.497 / 81.61 | element 2 |
| 3 | -333.559 | 0.15 | air |  |
| 4 | 95.3759 | 5.42 | 1.43875 / 94.93 | element 3 |
| 5 | 729.5905 | d5 | air |  |
| 6 | -286.6882 | 3.65 | 1.84666 / 23.78 | element 4 |
| 7 | -57.0915 | 1.6 | 1.497 / 81.61 | element 5 |
| 8 | 33.0091 | 2.71 | 1.8 / 29.84 | element 6 |
| 9 | 41.9887 | 4.69 | air |  |
| 10 | -48.8343 | 1.5 | 1.834 / 37.16 | element 7 |
| 11 | 254.9157 | d11 | air |  |
| 12 | infinity | 1.7 | air | stop |
| 13 | 37.0537 | 5.61 | 1.497 / 81.61 | element 8, asphere |
| 14 | -95.8319 | 6.21 | air | asphere |
| 15 | 54.3079 | 1.5 | 1.7847 / 26.29 | element 9 |
| 16 | 29.1473 | 7.07 | 1.497 / 81.61 | element 10 |
| 17 | -38.8564 | 0.15 | air |  |
| 18 | 172.9014 | 2.97 | 1.59282 / 68.63 | element 11 |
| 19 | -94.377 | 1.3 | 1.64769 / 33.79 | element 12 |
| 20 | -153.0318 | d20 | air |  |
| 21 | infinity | 2.15 | 1.92286 / 18.9 | element 13 |
| 22 | -70.3479 | 1 | 1.7432 / 49.29 | element 14 |
| 23 | 20.9142 | d23 | air | asphere |
| 24 | -180 | 1 | 1.5927 / 35.31 | element 15 |
| 25 | 29.1856 | d25 | air |  |
| 26 | 29.2737 | 9.34 | 1.8061 / 40.88 | element 16, asphere |
| 27 | -21.1546 | 1.3 | 1.64769 / 33.79 | element 17 |
| 28 | 1113.5701 | 24.7578 | air |  |
| 29 | infinity | 4 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -2.8598E-06 | -3.7238E-09 | 9.4799E-11 | -4.0541E-13 |
| 14 | 0 | 1.2064E-05 | -3.111E-09 | 1.0016E-10 | -4.2262E-13 |
| 23 | -0.6101 | 3.5215E-06 | 1.5005E-08 | -2.5606E-11 | 0 |
| 26 | -0.6856 | -1.7892E-06 | -3.4231E-09 | -1.2749E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.8 | mm | 0.163 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 28.2 | mm | 0.113 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.405 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 77.27 | mm | 0.309 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 28.2 | mm | 0.113 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 28.2 | mm | 0.113 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
