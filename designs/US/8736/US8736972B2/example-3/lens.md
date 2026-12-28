# Zoom lens, 11 elements, 2.96 to 6.96 mm, f/3.66 to 5.05

- lens: US8736972B2/example-3
- source: US8736972B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.96 to 6.96
- f_number: 3.66 to 5.05
- half_field_deg: 55.89 to 28.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 11 elements and 6 aspheric surfaces. The focal length is 2.96 to
6.96 mm at f/3.66 to 5.05, with a half field of 55.89 to 28.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d18 |
|---|---|---|---|---|---|---|
| 1 | 2.96 | 3.66 | 55.89 | 11.63417 | 8.47522 | 3 |
| 2 | 4.91 | 4.27 | 39.75 | 3.98852 | 7.95169 | 11.16918 |
| 3 | 6.96 | 5.05 | 28.8 | 1 | 3.6 | 18.5094 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4216.1852 | 0.6 | 1.8513 / 40.1 | element 1, asphere |
| 2 | 5.3683 | 2.6413 | air | asphere |
| 3 | infinity | 7.7 | 1.804 / 46.57 |  |
| 4 | infinity | 1.2 | air |  |
| 5 | -7.0995 | 0.5351 | 1.883 / 40.8 | element 2 |
| 6 | 18.5486 | 1.8998 | 1.8048 / 24.73 | element 3 |
| 7 | -9.4688 | d7 | air | asphere |
| 8 | infinity | 0.1 | air | stop |
| 9 | 7.0238 | 2.9989 | 1.5891 / 61.25 | element 4, asphere |
| 10 | -21.8747 | 1 | air | asphere |
| 11 | 8.893 | 1.3893 | 1.4969 / 81.6 | element 5 |
| 12 | -8.206 | 0.5 | 1.834 / 37.34 | element 6 |
| 13 | 7.9729 | 0.6128 | air |  |
| 14 | -12.6989 | 0.7262 | 1.7199 / 50.34 | element 7 |
| 15 | -9.5168 | d15 | air |  |
| 16 | 15.1315 | 2.3811 | 1.4969 / 81.6 | element 8 |
| 17 | -11 | 0.5 | 1.6989 / 30.05 | element 9 |
| 18 | -20.7664 | d18 | air |  |
| 19 | 8.4 | 3 | 1.4874 / 70.44 | element 10, asphere |
| 20 | -9.2 | 1 | 1.9036 / 31.31 | element 11 |
| 21 | -18.6066 | 0.5 | air |  |
| 22 | infinity | 0.2 | 1.5167 / 64.19 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.5167 / 64.19 |  |
| 25 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.32997E-04 | 9.81077E-06 | -3.4961E-07 | 3.32818E-09 |
| 2 | 0 | -5.57781E-04 | -2.2122E-05 | 2.23257E-06 | -1.03032E-07 |
| 7 | 0 | -2.2912E-05 | -7.02462E-06 | 7.27296E-07 | -2.4126E-08 |
| 9 | 0 | -5.42698E-05 | 2.84884E-05 | -3.99752E-06 | 3.52551E-07 |
| 10 | 0 | 3.33188E-04 | 4.47444E-05 | -5.9745E-06 | 4.98472E-07 |
| 19 | 0 | -2.9619E-04 | -2.19516E-05 | 3.85472E-07 | -2.49988E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.96 | mm | 0.0118 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 55.89 deg, position 1 | 3.65 | mm | 0.073 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 4.91 | mm | 0.0196 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 6.96 | mm | 0.0278 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
