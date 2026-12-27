# Zoom lens, 8 elements, 6.45 to 13.86 mm, f/3.8 to 4.96

- lens: US7760441B2/example-2
- source: US7760441B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 13.86
- f_number: 3.8 to 4.96
- half_field_deg: 32.15 to 15.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.45 to 13.86 mm at f/3.8
to 4.96, with a half field of 32.15 to 15.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.45 | 3.8 | 32.15 | 0.37 | 9.99 | 4.12 | 4.3 |
| 2 | 9.42 | 4.69 | 23.17 | 1.07 | 7.12 | 8.23 | 4.07 |
| 3 | 13.86 | 4.96 | 15.59 | 5.05 | 4.81 | 8.95 | 4.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.246 | 0.7 | 1.84666 / 23.78 | element 1 |
| 2 | 13.427 | 0.3 | air |  |
| 3 | 14.788 | 3.31 | 1.741 / 52.64 | element 2 |
| 4 | -132.762 | d4 | air |  |
| 5 | -29.056 | 0.7 | 1.52542 / 55.78 | element 3, asphere |
| 6 | 8.31 | 2.29 | air | asphere |
| 7 | -9.171 | 0.55 | 1.883 / 40.76 | element 4 |
| 8 | 47.831 | 1.35 | 1.92286 / 18.9 | element 5 |
| 9 | -22.979 | d9 | air |  |
| 10 | infinity | 0 | air | stop |
| 11 | 4.028 | 2.4 | 1.73077 / 40.51 | element 6, asphere |
| 12 | -25.22 | 0.1 | air | asphere |
| 13 | 6.662 | 0.54 | 1.92286 / 18.9 | element 7 |
| 14 | 2.948 | d14 | air |  |
| 15 | 28.7 | 2 | 1.6779 / 55.34 | element 8, asphere |
| 16 | -17.606 | d16 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -123.822 | 3.35608E-04 | 6.2697E-07 | 9.32877E-09 | 2.68311E-11 |
| 6 | 2.188 | 1.74251E-04 | -1.51404E-05 | 4.03487E-08 | -4.07113E-11 |
| 11 | -1.796 | 1.7932E-03 | 1.26608E-06 | -2.43435E-09 | -3.29548E-11 |
| 12 | 2.351 | 6.63127E-04 | -3.95308E-06 | 8.95305E-09 | 1.76054E-11 |
| 15 | -5.973 | 2.08145E-04 | -3.1122E-07 | -3.39168E-09 | -4.12341E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.15 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.42 | mm | 0.0377 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.78 | mm | 0.0231 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 13.86 | mm | 0.0554 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.68 | mm | 0.0267 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_3`
  (calculated 6.65281). The patent means something else, or the number was misread.
