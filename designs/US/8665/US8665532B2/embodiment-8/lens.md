# Zoom lens, 10 elements, 5.549 to 37.08 mm, f/3.41 to 6.41

- lens: US8665532B2/embodiment-8
- source: US8665532B2
- example: Embodiment 8, TABLE-US-00023 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.549 to 37.08
- f_number: 3.41 to 6.41
- half_field_deg: 37.37 to 5.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 5 aspheric surfaces. The focal length is 5.549 to 37.08 mm at f/3.41 to 6.41,
with a half field of 37.37 to 5.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.5488 | 3.40608 | 37.3716 | 0.33 | 10.7483 | 5.4943 | 4.1884 | 0.491272 |
| 2 | 14.3188 | 4.8413 | 15.1126 | 5.9905 | 5.068 | 12.5376 | 3.2396 | 0.45433 |
| 3 | 37.08 | 6.4118 | 5.9575 | 11.5402 | 0.89 | 19.3851 | 2.5778 | 0.460966 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.5542 | 0.65 | 1.84666 / 23.8 | element 1 |
| 2 | 11.4698 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 11.4698 | 3.3555 | 1.58332 / 59.1 | element 3 |
| 4 | -163.3277 | d4 | air | asphere |
| 5 | -236.2939 | 0.3 | 1.52996 / 55.8 | element 4 |
| 6 | 4.5774 | 2.8117 | air | asphere |
| 7 | -12.2261 | 0.3 | 1.816 / 46.6 | element 5 |
| 8 | 16.8916 | 0.4947 | air |  |
| 9 | 12.5707 | 0.8451 | 1.92286 / 20.9 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 0.3 | air | stop |
| 12 | 4.3667 | 1.9024 | 1.497 / 81.6 | element 7 |
| 13 | -249.2922 | 0.1 | air |  |
| 14 | 7.9073 | 1.2134 | 1.52996 / 55.8 | element 8, asphere |
| 15 | -9.4461 | 0.1 | air |  |
| 16 | -32.4283 | 0.4 | 1.58387 / 30.9 | element 9 |
| 17 | 3.9884 | d17 | air |  |
| 18 | 19.9185 | 1.3776 | 1.52996 / 55.8 | element 10, asphere |
| 19 | -28.6646 | d19 | air | asphere |
| 20 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | 1.45707E-05 | -7.0414E-08 | 1.09527E-08 | -4.93604E-10 | 8.96549E-12 | -5.91168E-14 |
| 6 | 0 | -2.15651E-04 | -2.09617E-05 | 2.17302E-06 | 6.08565E-09 | -1.54598E-08 | 7.0004E-10 |
| 14 | 0 | -3.13441E-03 | -1.14529E-04 | -2.39648E-06 | -2.4994E-07 | 0 | 0 |
| 18 | 0 | 4.31871E-04 | 1.23307E-05 | -2.3629E-06 | 6.25471E-08 | 0 | 0 |
| 19 | 0 | 7.27222E-04 | -1.13146E-05 | -2.24735E-06 | 7.23141E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5488 | mm | 0.0222 | printed | TABLE-US-00023 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.4914 | mm | 0.006 | printed | TABLE-US-00023 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.3716 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00023 or the text next to it |
| f_2 | focal length | position 2 | 14.3188 | mm | 0.0573 | printed | TABLE-US-00023 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.4546 | mm | 0.00716 | printed | TABLE-US-00023 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.1126 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00023 or the text next to it |
| f_3 | focal length | position 3 | 37.08 | mm | 0.148 | printed | TABLE-US-00023 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.46153 | mm | 0.0185 | printed | TABLE-US-00023 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.9575 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
