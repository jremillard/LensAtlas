# Zoom lens, 13 elements, 15.45 to 72.75 mm, f/3.61 to 5.77

- lens: US8934177B2/embodiment-9
- source: US8934177B2
- example: Embodiment 9, TABLE-US-00035 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 72.75
- f_number: 3.61 to 5.77
- half_field_deg: 38.1 to 8.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Managment Co., Ltd from the patent "Zoom lens system,
interchangeable lens apparatus and camera system". It has 13 elements and 4 aspheric surfaces. The
focal length is 15.45 to 72.75 mm at f/3.61 to 5.77, with a half field of 38.1 to 8.29 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.4499 | 3.60557 | 38.096 | 1 | 29.2061 | 3.1 | 8.0213 | 14.948934 |
| 2 | 33.5264 | 5.151 | 18.0306 | 8.9724 | 13.8201 | 5.2181 | 13.3165 | 14.948606 |
| 3 | 72.7498 | 5.76827 | 8.2907 | 17.814 | 2.0851 | 8.2611 | 13.167 | 14.947533 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.1076 | 1.3 | 1.84666 / 23.8 | element 1 |
| 2 | 21.7145 | 7.4202 | 1.72916 / 54.7 | element 2 |
| 3 | 540.134 | 0.1 | 1.5134 / 52.9 | element 3 |
| 4 | 779.2331 | d4 | air | asphere |
| 5 | 382.5264 | 1.15 | 1.91082 / 35.2 | element 4 |
| 6 | 11.9836 | 5.0922 | air |  |
| 7 | -31.6073 | 0.85 | 1.6968 / 55.5 | element 5 |
| 8 | 48.0116 | 0.15 | air |  |
| 9 | 24.8393 | 2.2618 | 1.94595 / 18 | element 6 |
| 10 | 127.011 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 10.787 | 2.3122 | 1.71736 / 29.5 | element 7 |
| 13 | 16.0009 | 0.15 | air |  |
| 14 | 12.2079 | 0.5 | 1.90366 / 31.3 | element 8 |
| 15 | 7.1851 | 4.6366 | 1.5067 / 70.5 | element 9 |
| 16 | 165.5585 | 2.1834 | air | asphere |
| 17 | 34.0233 | 3.0645 | 1.587 / 59.6 | element 10, asphere |
| 18 | -11.4129 | 0.5 | 1.8061 / 33.3 | element 11 |
| 19 | -19.5012 | d19 | air |  |
| 20 | 489.147 | 0.6 | 1.8045 / 39.6 | element 12 |
| 21 | 11.8643 | d21 | air |  |
| 22 | 56.9779 | 3.9516 | 1.5067 / 70.5 | element 13 |
| 23 | -43.4499 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 1.6958E-06 | 0 |
| 16 | 0 | 1.42517E-04 | 0 |
| 17 | 0 | -1.94715E-05 | -1.68147E-07 |
| 23 | 0 | -1.97231E-05 | -1.00963E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.4499 | mm | 0.0618 | printed | TABLE-US-00035 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.9499 | mm | 0.0598 | printed | TABLE-US-00035 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.096 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00035 or the text next to it |
| f_2 | focal length | position 2 | 33.5264 | mm | 0.134 | printed | TABLE-US-00035 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.95026 | mm | 0.0598 | printed | TABLE-US-00035 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.0306 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00035 or the text next to it |
| f_3 | focal length | position 3 | 72.7498 | mm | 0.291 | printed | TABLE-US-00035 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.95022 | mm | 0.0598 | printed | TABLE-US-00035 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.2907 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00035 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
