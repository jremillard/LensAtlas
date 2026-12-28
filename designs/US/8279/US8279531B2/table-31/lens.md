# Zoom lens, 9 elements, 5.06 to 22.062 mm, f/3.42 to 6.1

- lens: US8279531B2/table-31
- source: US8279531B2
- example: Table 31, TABLE-US-00031 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 22.062
- f_number: 3.42 to 6.1
- half_field_deg: 41.23 to 9.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to 22.062 mm at f/3.42 to 6.1,
with a half field of 41.23 to 9.67 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.41984 | 41.2302 | 16.6602 | 3.8 | 2.6 | 0.370616 |
| 2 | 10.9699 | 5.38986 | 19.341 | 8.015 | 5.2311 | 9.814 | 0.339383 |
| 3 | 22.0618 | 6.09991 | 9.6671 | 0.9 | 11.3415 | 10.8187 | 0.399041 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.6826 | 0.7 | 1.99 / 30 | element 1 |
| 2 | 9.882 | 2.32 | air | asphere |
| 3 | infinity | 8.76 | 1.84666 / 23.8 |  |
| 4 | infinity | 2.0715 | air |  |
| 5 | -7.3324 | 0.4 | 1.72916 / 54.7 | element 2 |
| 6 | 36.7937 | 1.4705 | 1.84666 / 23.8 | element 3 |
| 7 | -16.3904 | d7 | air |  |
| 8 | infinity | -0.2 | air | stop |
| 9 | 7.2431 | 2.3525 | 1.51443 / 63.3 | element 4, asphere |
| 10 | 27.3476 | 0.9973 | air |  |
| 11 | 7.5781 | 2.8997 | 1.497 / 81.6 | element 5 |
| 12 | -9.5294 | 0.4 | 1.8061 / 33.3 | element 6 |
| 13 | 19.4765 | 0.3 | air |  |
| 14 | 16.2468 | 1.6654 | 1.51443 / 63.3 | element 7, asphere |
| 15 | -13.2292 | d15 | air |  |
| 16 | -21.978 | 0.7 | 1.60602 / 57.4 | element 8, asphere |
| 17 | 7.0823 | d17 | air |  |
| 18 | 15.6443 | 2.7029 | 1.60602 / 57.4 | element 9, asphere |
| 19 | -15.9662 | 3 | air | asphere |
| 20 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -7.82078E-05 | -2.22356E-06 | 4.77213E-08 | -9.42847E-10 |
| 9 | -0.370659 | 1.88011E-04 | 1.95044E-06 | 7.98942E-08 | 3.71832E-09 |
| 14 | 0 | -1.38155E-03 | -6.73421E-06 | -6.05089E-07 | 0 |
| 16 | 0 | 1.46224E-04 | 2.48664E-06 | 1.18843E-08 | 0 |
| 18 | 0 | 2.48033E-04 | 1.83654E-07 | -4.07955E-07 | 0 |
| 19 | 0 | 7.39038E-04 | -2.40974E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00031 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37075 | mm | 0.006 | printed | TABLE-US-00031 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.2302 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00031 or the text next to it |
| f_2 | focal length | position 2 | 10.9699 | mm | 0.0439 | printed | TABLE-US-00031 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.3397 | mm | 0.006 | printed | TABLE-US-00031 or the text next to it |
| f_3 | focal length | position 3 | 22.0618 | mm | 0.0882 | printed | TABLE-US-00031 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.39958 | mm | 0.011 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
