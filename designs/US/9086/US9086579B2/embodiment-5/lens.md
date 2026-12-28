# Zoom lens, 6 elements, 5.401 to 20.035 mm, f/3.15 to 6.78

- lens: US9086579B2/embodiment-5
- source: US9086579B2
- example: Embodiment 5, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.401 to 20.035
- f_number: 3.15 to 6.78
- half_field_deg: 36.31 to 11.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 6 elements and 8 aspheric surfaces. The focal length is
5.401 to 20.035 mm at f/3.15 to 6.78, with a half field of 36.31 to 11.09 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.4011 | 3.14508 | 36.3075 | 12.8451 | 3.7057 | 3.9061 | 0.394187 |
| 2 | 10.4137 | 4.43124 | 20.9148 | 4.9201 | 9.3189 | 3.3583 | 0.36037 |
| 3 | 20.0353 | 6.78228 | 11.0948 | 0.5 | 18.5889 | 3.368 | 0.283453 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -231.5611 | 0.3 | 1.72916 / 54.7 | element 1 |
| 2 | 6.0271 | 1.8039 | air |  |
| 3 | 11.9603 | 1.361 | 1.6069 / 27 | element 2, asphere |
| 4 | 49.499 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 6 | 0.9689 | 1.52996 / 55.8 | element 3, asphere |
| 7 | 56.531 | 0.3 | air | asphere |
| 8 | 5.4805 | 1.1032 | 1.72916 / 54.7 | element 4 |
| 9 | -139.9538 | 0.5087 | air |  |
| 10 | -25.6909 | 0.6 | 1.6069 / 27 | element 5, asphere |
| 11 | 4.3539 | d11 | air | asphere |
| 12 | 42.986 | 1.6473 | 1.52996 / 55.8 | element 6, asphere |
| 13 | -14.154 | d13 | air | asphere |
| 14 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.13001E-04 | -2.06073E-05 | 2.51378E-07 | 9.96856E-08 | -2.13673E-09 |
| 4 | 0 | -4.17298E-04 | -3.98991E-05 | 3.1053E-06 | -7.21767E-08 | 1.12822E-09 |
| 6 | 0 | -8.39463E-04 | -2.49947E-04 | 4.03088E-05 | 1.72172E-06 | -8.37E-07 |
| 7 | 0 | -8.73551E-04 | -3.28184E-04 | 1.13161E-04 | -1.30775E-05 | 1.96E-07 |
| 10 | 0 | 7.52171E-03 | -2.00045E-03 | 4.66127E-04 | -5.41597E-05 | -4.70996E-13 |
| 11 | 0 | 1.22033E-02 | -1.96008E-03 | 5.33271E-04 | -7.13983E-05 | -1.12001E-13 |
| 12 | 0 | -4.35499E-04 | -4.70798E-05 | 1.31793E-05 | -9.41384E-07 | 2.09468E-08 |
| 13 | 0 | 2.65568E-04 | -1.99964E-04 | 2.74468E-05 | -1.52518E-06 | 2.9515E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4011 | mm | 0.0216 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.39417 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.3075 deg, position 1 | 3.485 | mm | 0.0697 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 10.4137 | mm | 0.0417 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.36037 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 20.0353 | mm | 0.0801 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.28344 | mm | 0.01 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
