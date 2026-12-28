# Zoom lens, 14 elements, 4.448 to 65.445 mm, f/3.44 to 6.16

- lens: US8542446B2/embodiment-1
- source: US8542446B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.448 to 65.445
- f_number: 3.44 to 6.16
- half_field_deg: 45.07 to 3.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 14 elements and 6 aspheric surfaces. The focal length is 4.448 to 65.445 mm at f/3.44 to
6.16, with a half field of 45.07 to 3.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d21 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4482 | 3.44055 | 45.0718 | 0.3 | 16.7953 | 3.4276 | 2.0635 | 0.482388 |
| 2 | 17.0693 | 4.49104 | 12.6331 | 10.7372 | 5.1183 | 9.1186 | 2.6166 | 0.508588 |
| 3 | 65.4446 | 6.16167 | 3.4043 | 21.3604 | 0.3 | 10.4391 | 6.6167 | 0.453829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.1223 | 0.75 | 1.84666 / 23.8 | element 1 |
| 2 | 24.3413 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 24.3413 | 2.5725 | 1.497 / 81.6 | element 3 |
| 4 | 669.018 | 0.15 | air |  |
| 5 | 24.1295 | 1.7968 | 1.72916 / 54.7 | element 4 |
| 6 | 79.1625 | d6 | air |  |
| 7 | 40.4152 | 0.5 | 1.87702 / 37 | element 5, asphere |
| 8 | 4.9264 | 3.7058 | air | asphere |
| 9 | -8.3381 | 0.3 | 1.72916 / 54.7 | element 6 |
| 10 | -88.0181 | 0.2287 | air |  |
| 11 | 27.6301 | 1.2146 | 1.94595 / 18 | element 7 |
| 12 | -34.0763 | d12 | air |  |
| 13 | 5.6165 | 2.1545 | 1.58332 / 59.1 | element 8, asphere |
| 14 | -22.7857 | 0.5034 | air | asphere |
| 15 | 8.0734 | 1.2625 | 1.497 / 81.6 | element 9 |
| 16 | -490.3546 | 0.01 | 1.56732 / 42.8 | element 10 |
| 17 | -490.3546 | 0.3 | 1.90366 / 31.3 | element 11 |
| 18 | 4.8127 | 0.3581 | air |  |
| 19 | 12.1596 | 1.2029 | 1.52996 / 55.8 | element 12 |
| 20 | -11.6483 | 0.4 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | 30.1612 | 0.5 | 1.883 / 40.8 | element 13 |
| 23 | 8.209 | d23 | air |  |
| 24 | 9.6856 | 2.2303 | 1.52996 / 55.8 | element 14, asphere |
| 25 | -93.787 | 2.3643 | air | asphere |
| 26 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -5.63481E-04 | 3.11555E-05 | -8.1775E-07 | 8.06105E-09 | 0 |
| 8 | 0 | -8.76674E-04 | -1.1242E-05 | 2.70324E-06 | -1.33807E-07 | 0 |
| 13 | 0 | -7.29201E-04 | -1.17969E-05 | -6.10823E-06 | 6.74583E-07 | -4.4824E-08 |
| 14 | 0 | 8.59168E-05 | -2.47587E-05 | -1.87567E-06 | 1.46231E-07 | -2.05601E-08 |
| 24 | 0 | -6.47588E-04 | 8.67198E-05 | -5.62682E-06 | 1.9311E-07 | -4.72323E-09 |
| 25 | 0 | -7.33472E-04 | 3.89493E-05 | -1.04425E-06 | -4.32516E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4482 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.48241 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.0718 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 17.0693 | mm | 0.0683 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.50874 | mm | 0.00853 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.6331 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 65.4446 | mm | 0.262 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.45483 | mm | 0.0327 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.4043 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (no ray gets through): the table does not give the printed height at the
  printed half field.
