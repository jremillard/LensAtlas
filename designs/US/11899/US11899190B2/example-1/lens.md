# Zoom lens, 11 elements, 20.805 to 57.632 mm, f/3.56 to 5.82

- lens: US11899190B2/example-1
- source: US11899190B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.805 to 57.632
- f_number: 3.56 to 5.82
- half_field_deg: 46.52 to 20.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, image capture device, and camera system". It has 11 elements and 4 aspheric surfaces. The
focal length is 20.805 to 57.632 mm at f/3.56 to 5.82, with a half field of 46.52 to 20.22 degrees.
The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 20.8055 | 3.55615 | 46.5161 | 0.5 | 19.8796 | 3.3822 | 11.9161 |
| 2 | 34.6275 | 4.51096 | 31.8978 | 8.1168 | 8.5912 | 5.5637 | 21.6852 |
| 3 | 57.6324 | 5.81812 | 20.2227 | 22.5853 | 2.4765 | 6.856 | 36.6921 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.8474 | 4.2394 | 1.58913 / 61.3 | element 1 |
| 2 | 452.2494 | d2 | air |  |
| 3 | 52.1142 | 1.1 | 2.001 / 29.1 | element 2 |
| 4 | 14.9198 | 9.2831 | air |  |
| 5 | -54.187 | 3.575 | 1.59283 / 68.6 | element 3 |
| 6 | 17.8952 | 8.74 | 1.85883 / 30 | element 4 |
| 7 | -40.0279 | 0.5866 | air |  |
| 8 | -30.763 | 0.8 | 1.834 / 37.3 | element 5 |
| 9 | 712.1901 | d9 | air |  |
| 10 | infinity | 1.4 | air | stop |
| 11 | 18.5534 | 3.54 | 1.80998 / 40.9 | element 6, asphere |
| 12 | 66.9979 | 0.801 | air | asphere |
| 13 | 35.5905 | 3.1266 | 1.497 / 81.6 | element 7 |
| 14 | -35.5905 | 1.8733 | air |  |
| 15 | infinity | 0.6 | 1.8061 / 33.3 | element 8 |
| 16 | 10.2222 | 4.7846 | 1.497 / 81.6 | element 9 |
| 17 | -24.6199 | d17 | air |  |
| 18 | -27.5564 | 1.1833 | 1.58313 / 59.5 | element 10, asphere |
| 19 | 191.0158 | d19 | air | asphere |
| 20 | -47.0454 | 2.6843 | 1.92286 / 20.9 | element 11 |
| 21 | -34.6132 | 21.4551 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | 0 | -4.06579E-07 | -1.51085E-07 | -1.30108E-10 | 9.76551E-13 | -2.89506E-13 | 0 |
| 12 | 0 | 3.76357E-05 | -2.51451E-07 | 2.94985E-09 | -5.5388E-11 | 0 | 0 |
| 18 | 0 | 2.76685E-04 | -4.52645E-06 | 5.61616E-08 | -3.12569E-10 | 4.54348E-13 | -3.13535E-15 |
| 19 | 0 | 2.76186E-04 | -3.93458E-06 | 2.41588E-08 | 5.03343E-10 | -1.15334E-11 | 6.90534E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.8055 | mm | 0.0832 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.5161 deg, position 1 | 19.6 | mm | 0.392 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 34.6275 | mm | 0.139 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 57.6324 | mm | 0.231 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
