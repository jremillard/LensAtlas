# Zoom lens, 16 elements, 4.6 to 124.328 mm, f/2.9 to 6.09

- lens: US8339501B2/embodiment-10
- source: US8339501B2
- example: Embodiment 10, TABLE-US-00029 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6 to 124.328
- f_number: 2.9 to 6.09
- half_field_deg: 43.38 to 1.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 16 elements and 4 aspheric surfaces. The focal length is 4.6 to 124.328 mm at f/2.9 to 6.09,
with a half field of 43.38 to 1.78 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d15 | d24 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.5997 | 2.89948 | 43.3785 | 0.236 | 31.5951 | 3 | 10.3872 | 6.9885 | 0.879399 |
| 2 | 23.92 | 3.92751 | 9.2546 | 25.3951 | 5.9834 | 2 | 20.6588 | 16.9953 | 0.874064 |
| 3 | 124.3283 | 6.08852 | 1.7833 | 45.8431 | 2.1719 | 0 | 43.4677 | 6.6496 | 0.858603 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.789 | 1.25 | 1.85026 / 32.3 | element 1 |
| 2 | 40.907 | 0.44 | air |  |
| 3 | 41.192 | 5.428 | 1.497 / 81.6 | element 2 |
| 4 | -318.815 | 0.15 | air |  |
| 5 | 37.555 | 3.384 | 1.618 / 63.3 | element 3 |
| 6 | 145.93 | d6 | air |  |
| 7 | 192.241 | 1.2 | 1.8047 / 41 | element 4, asphere |
| 8 | 7.088 | 4.715 | air | asphere |
| 9 | -20.466 | 0.7 | 1.8042 / 46.5 | element 5 |
| 10 | 22.642 | 0.01 | 1.56732 / 42.8 | element 6 |
| 11 | 22.642 | 1.488 | 1.92286 / 20.9 | element 7 |
| 12 | 297.562 | 0.15 | air |  |
| 13 | 20.014 | 1.27 | 1.92286 / 20.9 | element 8 |
| 14 | 50.677 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | infinity | 1.2 | air |  |
| 17 | 13.167 | 1.785 | 1.58332 / 59.1 | element 9, asphere |
| 18 | -96.021 | 4.175 | air |  |
| 19 | 25.759 | 1.256 | 1.62299 / 58.1 | element 10 |
| 20 | -41.299 | 0.01 | 1.56732 / 42.8 | element 11 |
| 21 | -41.299 | 0.7 | 1.8061 / 33.3 | element 12 |
| 22 | 12.983 | 0.5 | air |  |
| 23 | 30.871 | 1.557 | 1.497 / 81.6 | element 13 |
| 24 | -19.557 | d24 | air |  |
| 25 | 20.523 | 2.173 | 1.60602 / 57.4 | element 14, asphere |
| 26 | -27.467 | 0.01 | 1.56732 / 42.8 | element 15 |
| 27 | -27.467 | 0.6 | 1.71736 / 29.5 | element 16 |
| 28 | -447.824 | d28 | air |  |
| 29 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 1.22132E-04 | -2.75188E-06 | 4.30462E-08 | -5.07521E-10 | 2.38412E-12 |
| 8 | 0 | 7.78501E-05 | -3.68569E-06 | 5.45056E-08 | 1.51117E-09 | -1.25842E-10 |
| 17 | 0 | -7.71179E-05 | 1.26485E-07 | -3.07776E-09 | 0 | 0 |
| 25 | 0 | 3.066E-06 | -4.34242E-08 | 2.31791E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5997 | mm | 0.0184 | printed | TABLE-US-00029 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.87936 | mm | 0.006 | printed | TABLE-US-00029 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.3785 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00029 or the text next to it |
| f_2 | focal length | position 2 | 23.92 | mm | 0.0957 | printed | TABLE-US-00029 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87402 | mm | 0.012 | printed | TABLE-US-00029 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.2546 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00029 or the text next to it |
| f_3 | focal length | position 3 | 124.3283 | mm | 0.497 | printed | TABLE-US-00029 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.85955 | mm | 0.0622 | printed | TABLE-US-00029 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.7833 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
