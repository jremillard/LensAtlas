# Zoom lens, 16 elements, 8.382 to 17.614 mm, f/2.93 to 4.05

- lens: US10338361B2/example-4
- source: US10338361B2
- example: Practical Example 4, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.382 to 17.614
- f_number: 2.93 to 4.05
- half_field_deg: 52.6 to 31.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging optical
system, imaging apparatus, and camera system". It has 16 elements and 6 aspheric surfaces. The focal
length is 8.382 to 17.614 mm at f/2.93 to 4.05, with a half field of 52.6 to 31.27 degrees. The
table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d18 | d21 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.3823 | 2.93252 | 52.5951 | 21.2511 | 1.5 | 7.9817 | 1.1732 | 14.194836 |
| 2 | 11.6241 | 3.64247 | 42.3035 | 9.9072 | 3.9101 | 5.5755 | 3.9661 | 14.239879 |
| 3 | 17.6145 | 4.04959 | 31.2664 | 0.883 | 7.0522 | 2.431 | 10.8213 | 14.371571 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.2308 | 1.2 | 1.81465 / 42.1 | element 1 |
| 2 | 16.71 | 3.4428 | air |  |
| 3 | 15.5119 | 1.5 | 1.73714 / 53.6 | element 2, asphere |
| 4 | 9.0222 | 8.8197 | air | asphere |
| 5 | -89.4571 | 0.7 | 1.437 / 95.1 | element 3 |
| 6 | 16.2061 | 1.9706 | air |  |
| 7 | 18.3802 | 6.9846 | 1.8398 / 34.5 | element 4 |
| 8 | 73.0746 | 0.7 | 1.61572 / 60.6 | element 5 |
| 9 | 33.8186 | d9 | air |  |
| 10 | 227.9903 | 4.7936 | 1.70229 / 47.6 | element 6, asphere |
| 11 | -25.0771 | 0.8876 | air |  |
| 12 | infinity | 3.3399 | air | stop |
| 13 | -43.855 | 2.2497 | 1.83948 / 21.3 | element 7 |
| 14 | -9.7346 | 0.5 | 1.99985 / 29.1 | element 8 |
| 15 | 16.8239 | 2.8412 | 1.68256 / 49.9 | element 9 |
| 16 | -18.8636 | 0.3 | air |  |
| 17 | 28.7635 | 3.2234 | 1.497 / 81.5 | element 10 |
| 18 | -15.2016 | d18 | air |  |
| 19 | -2735.9157 | 2.7091 | 1.94607 / 18 | element 11 |
| 20 | -13.0309 | 0.7 | 1.91026 / 23.8 | element 12 |
| 21 | 25.0561 | d21 | air |  |
| 22 | 23.8003 | 3.6232 | 1.55352 / 64.4 | element 13, asphere |
| 23 | -23.8202 | 0.7234 | air |  |
| 24 | -122.9191 | 0.5 | 1.85513 / 29.2 | element 14 |
| 25 | 12.077 | 2.6237 | 1.60232 / 61.3 | element 15 |
| 26 | 26 | d26 | air |  |
| 27 | 36.3654 | 2.3173 | 1.82115 / 24.1 | element 16, asphere |
| 28 | 667.8754 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -2.96056 | 9.31763E-05 | -9.55483E-07 | 6.19211E-09 | -2.50016E-11 | 4.27081E-14 |
| 4 | -0.56431 | -9.01357E-06 | -1.29278E-06 | 5.16435E-09 | -2.42864E-11 | 0 |
| 10 | 0 | -6.71562E-05 | -1.32428E-07 | -8.19736E-11 | 0 | 0 |
| 22 | 0 | -5.0416E-05 | -5.48566E-08 | -6.62282E-11 | 0 | 0 |
| 27 | 0 | 9.09316E-06 | 2.10645E-07 | -2.2046E-09 | 0 | 0 |
| 28 | 0 | 1.95692E-05 | 2.05369E-07 | -2.72082E-09 | 1.26295E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.3823 | mm | 0.0335 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.19636 | mm | 0.0568 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 52.5951 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 11.6241 | mm | 0.0465 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.24169 | mm | 0.057 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 17.6145 | mm | 0.0705 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.37416 | mm | 0.0575 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
