# Zoom lens, 8 elements, 3.4 to 18.818 mm, f/2.48 to 7.16

- lens: US9274326B2/embodiment-4
- source: US9274326B2
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.4 to 18.818
- f_number: 2.48 to 7.16
- half_field_deg: 51.07 to 11.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 8 elements and 10 aspheric surfaces. The focal length is
3.4 to 18.818 mm at f/2.48 to 7.16, with a half field of 51.07 to 11.75 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 3.4 | 2.48054 | 51.0699 | 11.5653 | 2.3 | 1.6 | 0.494437 |
| 2 | 7.9307 | 3.84164 | 26.3652 | 3.8226 | 3.1791 | 4.884 | 0.52537 |
| 3 | 18.8178 | 7.16168 | 11.7549 | 0.5 | 4.5 | 12.9653 | 0.457725 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.0658 | 0.3 | 1.72916 / 54.7 | element 1 |
| 2 | 6.6021 | 4.0208 | air |  |
| 3 | 23.671 | 0.3 | 1.8047 / 41 | element 2, asphere |
| 4 | 5.2311 | 1.5636 | air | asphere |
| 5 | 7.1919 | 1.2573 | 2.102 / 16.8 | element 3, asphere |
| 6 | 9.7518 | d6 | air | asphere |
| 7 | infinity | -0.2 | air | stop |
| 8 | 3.6529 | 2.1874 | 1.59282 / 68.6 | element 4 |
| 9 | -10.9302 | 0.4 | 2.00272 / 19.3 | element 5 |
| 10 | -51.3542 | 0.5921 | air |  |
| 11 | 2.9179 | 0.6 | 1.52996 / 55.8 | element 6, asphere |
| 12 | 2.6197 | d12 | air | asphere |
| 13 | 11.9975 | 0.6 | 1.52996 / 55.8 | element 7, asphere |
| 14 | 5.1618 | d14 | air | asphere |
| 15 | 22.1042 | 2.0075 | 1.52996 / 55.8 | element 8, asphere |
| 16 | -11.5117 | 0.31 | air | asphere |
| 17 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.79856E-03 | -1.98888E-04 | 5.6336E-06 | -6.21223E-08 | 0 | 0 | 0 |
| 4 | 0 | 2.22228E-03 | -1.11329E-05 | -8.09093E-06 | 1.70162E-07 | 0 | 0 | 0 |
| 5 | 0 | -1.68045E-03 | 1.46077E-04 | -8.56592E-06 | 4.90128E-07 | -3.07393E-08 | 9.71477E-10 | -1.15641E-11 |
| 6 | 0 | -1.7852E-03 | 1.20333E-04 | -5.89848E-06 | 1.13054E-07 | -1.81665E-09 | 0 | 0 |
| 11 | 0 | -4.48727E-03 | -1.10044E-03 | -4.86559E-04 | 7.62243E-06 | 9.47513E-07 | 0 | 0 |
| 12 | 0 | 2.05677E-03 | -7.60393E-05 | -1.02036E-03 | 1.05782E-04 | 0 | 0 | 0 |
| 13 | 0 | -1.72924E-02 | 3.53661E-03 | -2.40979E-04 | 9.59981E-06 | 0 | 0 | 0 |
| 14 | 0 | -1.77426E-02 | 3.72318E-03 | -3.3195E-04 | 1.6001E-05 | 0 | 0 | 0 |
| 15 | 0 | -3.36741E-03 | 3.91024E-04 | -1.46777E-05 | 2.12339E-07 | 0 | 0 | 0 |
| 16 | 0 | -5.18975E-03 | 7.71201E-04 | -3.63196E-05 | 5.98712E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.4 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49431 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 51.0699 deg, position 1 | 3.42 | mm | 0.0684 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 7.9307 | mm | 0.0317 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52508 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.3652 deg, position 2 | 3.902 | mm | 0.078 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 18.8178 | mm | 0.0753 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.45673 | mm | 0.00941 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.7549 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.59052): compared at half of the printed wide half angle;
  the printed 51.0699 deg is the half field.
- **Doubtful value** `ih_2` (calculated 3.98789): the printed height is that without distortion.
