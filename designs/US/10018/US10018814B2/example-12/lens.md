# Zoom lens, 16 elements, 16.48 to 58.22 mm, f/2.88 to 4.49

- lens: US10018814B2/example-12
- source: US10018814B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 58.22
- f_number: 2.88 to 4.49
- half_field_deg: 40.8 to 13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 16 elements and 7 aspheric surfaces. The focal length
is 16.48 to 58.22 mm at f/2.88 to 4.49, with a half field of 40.8 to 13 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.88 | 40.8 | 1 | 18.296 | 3 | 2.354 | 3.12 |
| 2 | 34.23 | 3.99 | 22 | 10.016 | 5.24 | 6.945 | 18.768 | 2.848 |
| 3 | 58.22 | 4.49 | 13 | 25 | 0.8 | 6.827 | 30.128 | 1.986 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.40832 | 1.5 | 1.94594 / 18 | element 1 |
| 2 | 34.66455 | 6.713 | 1.804 / 46.6 | element 2 |
| 3 | 127.07483 | d3 | air |  |
| 4 | 55.81938 | 1 | 1.804 / 46.6 | element 3 |
| 5 | 11.58349 | 9.722 | air |  |
| 6 | -46.8655 | 1 | 1.72903 / 54 | element 4, asphere |
| 7 | 51.87909 | 0.783 | air | asphere |
| 8 | 59.79626 | 2.014 | 1.94594 / 18 | element 5 |
| 9 | -2186.0728 | d9 | air |  |
| 10 | 27.26861 | 3.2 | 1.72903 / 54 | element 6, asphere |
| 11 | -129.16671 | 1.8 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 68.38177 | 2.869 | 1.48749 / 70.3 | element 7 |
| 14 | 202.75413 | 1 | 1.78472 / 25.6 | element 8 |
| 15 | 39.83391 | 1.2 | air |  |
| 16 | 142.37742 | 0.85 | 1.72903 / 54 | element 9, asphere |
| 17 | 16.28016 | 4.757 | 1.49782 / 82.6 | element 10 |
| 18 | -23.81991 | d18 | air |  |
| 19 | 34.83439 | 2.38 | 1.49782 / 82.6 | element 11 |
| 20 | -181.29602 | d20 | air |  |
| 21 | 318.18531 | 2 | 1.6935 / 53.2 | element 12, asphere |
| 22 | 79.44709 | 2.209 | air |  |
| 23 | -45.33154 | 1 | 1.77377 / 47.2 | element 13 |
| 24 | -60.05145 | 7.053 | air | asphere |
| 25 | -1295.5484 | 5 | 1.59255 / 67.9 | element 14, asphere |
| 26 | -26.79305 | 1.384 | air |  |
| 27 | -28.73919 | 4.2 | 1.59319 / 67.9 | element 15 |
| 28 | -20.59136 | d28 | air |  |
| 29 | -30.60749 | 0.85 | 1.80809 / 22.7 | element 16 |
| 30 | -206.61166 | 12.997 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.2955E-05 | 2.50726E-07 | -1.33649E-09 | -9.20595E-12 |
| 7 | 0 | -6.40436E-05 | 3.01735E-07 | -2.60073E-09 | 0 |
| 10 | 0 | -1.8519E-05 | -4.30274E-09 | -2.1414E-10 | 6.29617E-13 |
| 16 | 0 | 1.21548E-05 | -3.28136E-08 | 1.45941E-09 | -1.15076E-11 |
| 21 | 0 | -2.85327E-05 | 8.17418E-08 | 1.11021E-09 | 0 |
| 24 | 0 | -3.56325E-05 | 1.57588E-07 | 3.97044E-10 | 5.59729E-12 |
| 25 | 0 | -4.55529E-05 | 4.82262E-08 | 1.53635E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.997 | mm | 0.052 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.8 deg, position 1 | 13.01 | mm | 0.26 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 34.23 | mm | 0.137 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.997 | mm | 0.052 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 58.22 | mm | 0.233 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.997 | mm | 0.052 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
