# Zoom lens, 17 elements, 4.601 to 124.316 mm, f/2.9 to 6.1

- lens: US8339501B2/embodiment-9
- source: US8339501B2
- example: Embodiment 9, TABLE-US-00026 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.601 to 124.316
- f_number: 2.9 to 6.1
- half_field_deg: 42.22 to 1.78
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 17 elements and 4 aspheric surfaces. The focal length is 4.601 to 124.316 mm at f/2.9 to 6.1,
with a half field of 42.22 to 1.78 degrees. The table gives 3 positions.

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
| 1 | 4.6013 | 2.90078 | 42.2179 | 0.236 | 31.789 | 3 | 10.3343 | 6.9861 | 0.89072 |
| 2 | 23.9175 | 4.03218 | 9.2416 | 24.9248 | 6.054 | 2 | 21.4906 | 16.8667 | 0.875524 |
| 3 | 124.3159 | 6.10179 | 1.7832 | 45.836 | 2.1719 | 0 | 43.6032 | 6.895 | 0.835668 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.0787 | 1.25 | 1.85026 / 32.3 | element 1 |
| 2 | 41.0059 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 41.0059 | 5.428 | 1.497 / 81.6 | element 3 |
| 4 | -328.6218 | 0.15 | air |  |
| 5 | 37.6739 | 3.3838 | 1.618 / 63.3 | element 4 |
| 6 | 148.1425 | d6 | air |  |
| 7 | 144.2095 | 1.2 | 1.8047 / 41 | element 5, asphere |
| 8 | 6.9827 | 4.7152 | air | asphere |
| 9 | -20.4063 | 0.7 | 1.8042 / 46.5 | element 6 |
| 10 | 22.392 | 0.01 | 1.56732 / 42.8 | element 7 |
| 11 | 22.392 | 1.488 | 1.92286 / 20.9 | element 8 |
| 12 | 284.0475 | 0.15 | air |  |
| 13 | 19.834 | 1.2697 | 1.92286 / 20.9 | element 9 |
| 14 | 50.265 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | infinity | 1.2 | air |  |
| 17 | 13.165 | 1.7847 | 1.58332 / 59.1 | element 10, asphere |
| 18 | -95.974 | 4.175 | air |  |
| 19 | 25.7823 | 1.256 | 1.62299 / 58.1 | element 11 |
| 20 | -41.3991 | 0.01 | 1.56732 / 42.8 | element 12 |
| 21 | -41.3991 | 0.7 | 1.8061 / 33.3 | element 13 |
| 22 | 12.9877 | 0.5003 | air |  |
| 23 | 32.2567 | 1.5568 | 1.497 / 81.6 | element 14 |
| 24 | -19.0205 | d24 | air |  |
| 25 | 20.5781 | 2.1734 | 1.60602 / 57.4 | element 15, asphere |
| 26 | -27.608 | 0.01 | 1.56732 / 42.8 | element 16 |
| 27 | -27.608 | 0.6 | 1.71736 / 29.5 | element 17 |
| 28 | -537.5179 | d28 | air |  |
| 29 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | 1.26112E-04 | -2.71189E-06 | 4.34753E-08 | -5.03943E-10 | 2.35625E-12 |
| 8 | 0 | 8.02387E-05 | -4.12155E-06 | 7.28579E-08 | 1.69321E-09 | -1.30855E-10 |
| 17 | 0 | -7.6777E-05 | 1.2817E-07 | -5.3804E-09 | 0 | 0 |
| 25 | 0 | 4.78494E-06 | -9.75613E-08 | 2.23885E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6013 | mm | 0.0184 | printed | TABLE-US-00026 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89068 | mm | 0.006 | printed | TABLE-US-00026 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.2179 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00026 or the text next to it |
| f_2 | focal length | position 2 | 23.9175 | mm | 0.0957 | printed | TABLE-US-00026 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87548 | mm | 0.012 | printed | TABLE-US-00026 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.2416 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00026 or the text next to it |
| f_3 | focal length | position 3 | 124.3159 | mm | 0.497 | printed | TABLE-US-00026 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.8366 | mm | 0.0622 | printed | TABLE-US-00026 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.7832 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
