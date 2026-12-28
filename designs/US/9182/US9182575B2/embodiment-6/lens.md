# Zoom lens, 8 elements, 4.553 to 21.581 mm, f/2.89 to 6.09

- lens: US9182575B2/embodiment-6
- source: US9182575B2
- example: Embodiment 6, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.553 to 21.581
- f_number: 2.89 to 6.09
- half_field_deg: 41.88 to 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 8 elements and 5 aspheric surfaces. The focal length is
4.553 to 21.581 mm at f/2.89 to 6.09, with a half field of 41.88 to 10.1 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5528 | 2.89308 | 41.8796 | 13.1497 | 3.3156 | 3.4993 | 0.815258 |
| 2 | 10.2951 | 4.73186 | 20.9264 | 4.0849 | 10.566 | 3.1773 | 0.791993 |
| 3 | 21.5805 | 6.0856 | 10.0954 | 0.3 | 23.8497 | 2.6559 | 0.741283 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 388.354 | 0.3 | 1.772 / 50 | element 1, asphere |
| 2 | 5.007 | 2.02 | air | asphere |
| 3 | 8.818 | 1.171 | 1.99537 / 20.7 | element 2 |
| 4 | 14.8 | d4 | air |  |
| 5 | 4.764 | 1.223 | 1.80434 / 40.8 | element 3, asphere |
| 6 | 20.425 | 0.15 | air |  |
| 7 | 6.321 | 0.976 | 1.72 / 50.3 | element 4 |
| 8 | 83.092 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | 83.092 | 0.3 | 1.84666 / 23.8 | element 6 |
| 10 | 3.46 | 0.798 | air |  |
| 11 | 25.798 | 0.558 | 1.834 / 37.3 | element 7 |
| 12 | -25.424 | 0.448 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 30.817 | 1.383 | 1.51835 / 70.3 | element 8, asphere |
| 15 | -14.498 | d15 | air | asphere |
| 16 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.70236E-04 | 1.57345E-05 | -3.38808E-07 | -1.66954E-09 | 1.55183E-10 | -1.58235E-12 | 0 |
| 2 | -3.9026 | 3.09719E-03 | -1.5854E-04 | 1.10039E-05 | -4.56689E-07 | 8.76183E-09 | -1.02722E-11 | -1.39663E-12 |
| 5 | 0 | -5.29795E-04 | -1.86252E-05 | -1.72108E-06 | 2.29543E-07 | 4.49667E-10 | -1.70054E-09 | 0 |
| 14 | 0 | 6.43797E-04 | -1.59684E-04 | 1.78702E-05 | -1.01388E-06 | 2.02058E-08 | 0 | 0 |
| 15 | 0 | 1.00911E-03 | -1.8149E-04 | 1.93687E-05 | -1.05735E-06 | 2.05281E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5528 | mm | 0.0182 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.81535 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.8796 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 10.2951 | mm | 0.0412 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.79222 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.9264 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 21.5805 | mm | 0.0863 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.74193 | mm | 0.0108 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.0954 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
