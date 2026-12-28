# Zoom lens, 12 elements, 4.3 to 48.297 mm, f/3.3 to 5.09

- lens: US8149297B2/embodiment-6
- source: US8149297B2
- example: Embodiment 6, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 48.297
- f_number: 3.3 to 5.09
- half_field_deg: 42.24 to 4.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zooms lens system, imaging device and camera".
It has 12 elements and 3 aspheric surfaces. The focal length is 4.3 to 48.297 mm at f/3.3 to 5.09,
with a half field of 42.24 to 4.18 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.3003 | 3.30034 | 42.2415 | 0.3385 | 15.7811 | 3.8693 | 3.7803 | 0.882545 |
| 2 | 13.8516 | 4.30939 | 14.5304 | 9.0743 | 4.9408 | 3.7207 | 8.4872 | 0.876001 |
| 3 | 48.2969 | 5.0891 | 4.1801 | 19.1391 | 1 | 12.5542 | 2.648 | 0.876249 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.544 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 19.987 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 19.987 | 2.87 | 1.497 / 81.6 | element 3 |
| 4 | 120.239 | 0.142 | air |  |
| 5 | 20.774 | 2.172 | 1.72916 / 54.7 | element 4 |
| 6 | 67.871 | d6 | air |  |
| 7 | 41.357 | 0.4 | 1.883 / 40.8 | element 5 |
| 8 | 5.152 | 2.915 | air |  |
| 9 | -27.955 | 0.4 | 1.7725 / 49.6 | element 6 |
| 10 | 11.372 | 0.286 | air |  |
| 11 | 9.425 | 1.611 | 1.92286 / 20.9 | element 7 |
| 12 | 65.841 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 4.35 | 1.715 | 1.497 / 81.6 | element 8 |
| 15 | 8241.759 | 1.156 | air |  |
| 16 | 7.934 | 1.399 | 1.80359 / 40.8 | element 9, asphere |
| 17 | 31.146 | 0.01 | 1.56732 / 42.8 | element 10 |
| 18 | 31.146 | 0.4 | 1.84666 / 23.8 | element 11 |
| 19 | 5.058 | d19 | air |  |
| 20 | 11.63 | 1.578 | 1.51835 / 70.3 | element 12, asphere |
| 21 | -1903.051 | d21 | air | asphere |
| 22 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 16 | -0.12407 | -1.65034E-03 | -2.63288E-04 | 1.09388E-04 | -3.79097E-05 | 5.75503E-06 | -3.50589E-07 | 2.34044E-09 |
| 20 | 0 | -8.55641E-04 | 8.74534E-05 | -9.57579E-06 | 1.53163E-07 | 1.18612E-08 | -3.07707E-10 | 0 |
| 21 | 0 | -9.31885E-04 | 9.85909E-05 | -1.39087E-05 | 7.02514E-07 | -2.23761E-08 | 5.33044E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.3003 | mm | 0.0172 | printed | TABLE-US-00017 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88271 | mm | 0.006 | printed | TABLE-US-00017 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.2415 deg, position 1 | 3.49 | mm | 0.0698 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 13.8516 | mm | 0.0554 | printed | TABLE-US-00017 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87633 | mm | 0.00693 | printed | TABLE-US-00017 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.5304 deg, position 2 | 3.6 | mm | 0.072 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 48.2969 | mm | 0.193 | printed | TABLE-US-00017 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87705 | mm | 0.0241 | printed | TABLE-US-00017 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.1801 deg, position 3 | 3.6 | mm | 0.072 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
