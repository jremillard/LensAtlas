# Telephoto lens, 19 elements, 588.007 mm, f/4.12

- lens: US12366729B2/example-5
- source: US12366729B2
- example: Example 5, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 588.007
- f_number: 4.12
- half_field_deg: 2.09
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing optical system". It has 19 elements with spherical surfaces only. The focal length
is 588.007 mm at f/4.12, with a half field of 2.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.09275 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 421.5344 | 9.5 | 1.5186 / 69.89 | element 1 |
| 2 | 2273.4202 | 10 | air |  |
| 3 | 219.9159 | 12.5 | 1.433852 / 95.25 | element 2 |
| 4 | 1465.6544 | 112.6586 | air |  |
| 5 | 163.3272 | 11.5 | 1.433852 / 95.25 | element 3 |
| 6 | -838.0975 | 1.2 | air |  |
| 7 | -821.7653 | 2.8 | 1.738 / 32.26 | element 4 |
| 8 | 356.0157 | 20 | air |  |
| 9 | 106.9038 | 8.5 | 1.66382 / 27.35 | element 5 |
| 10 | 394.1116 | 0.3 | air |  |
| 11 | 359.0766 | 2.0667 | 1.738 / 32.26 | element 6 |
| 12 | 66.1994 | 7.2 | 1.49782 / 82.57 | element 7 |
| 13 | 116.1691 | 46.938 | air |  |
| 14 | 101.0494 | 7.0439 | 1.59349 / 66.99 | element 8 |
| 15 | 529.39 | 3.4 | air |  |
| 16 | 213.4123 | 5.7514 | 1.69895 / 30.13 | element 9 |
| 17 | -792.722 | 3.3197 | 1.883 / 40.66 | element 10 |
| 18 | 81.1324 | 24.7327 | air |  |
| 19 | infinity | 2.864 | air | stop |
| 20 | -610.2519 | 3.0896 | 1.79504 / 28.69 | element 11 |
| 21 | -102.5924 | 1.7 | 1.64 / 60.2 | element 12 |
| 22 | 103.0186 | 2.7072 | air |  |
| 23 | -377.8312 | 1.8 | 1.755 / 52.34 | element 13 |
| 24 | 625.3973 | 3.4765 | air |  |
| 25 | 117.2113 | 2.1894 | 1.6727 / 32.19 | element 14 |
| 26 | 205.1647 | 43.6025 | air |  |
| 27 | 92.0719 | 4.6883 | 1.6779 / 50.67 | element 15 |
| 28 | -266.4131 | 1.7 | 1.83481 / 42.73 | element 16 |
| 29 | -358.3293 | 16.4849 | air |  |
| 30 | infinity | 1.5 | 1.5168 / 64.14 |  |
| 31 | infinity | 9.9184 | air |  |
| 32 | 395.0122 | 1.7 | 1.72 / 43.61 | element 17 |
| 33 | 36.0213 | 10.1507 | 1.720467 / 34.71 | element 18 |
| 34 | -53.5346 | 1 | air |  |
| 35 | -51.1252 | 1.7 | 2.001 / 29.12 | element 19 |
| 36 | 400 | 69.9789 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 588.0074 | mm | 2.35 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 69.9789 | mm | 0.294 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.09275 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
