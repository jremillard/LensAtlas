# Zoom lens, 8 elements, 3.342 to 15.612 mm, f/3.06 to 7.19

- lens: US9274326B2/embodiment-2
- source: US9274326B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.342 to 15.612
- f_number: 3.06 to 7.19
- half_field_deg: 67.84 to 14.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 8 elements and 10 aspheric surfaces. The focal length is
3.342 to 15.612 mm at f/3.06 to 7.19, with a half field of 67.84 to 14.69 degrees. The table gives 3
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
| 1 | 3.342 | 3.05834 | 67.8414 | 10.5789 | 2.2918 | 1.6082 | 0.488074 |
| 2 | 7.2113 | 4.37173 | 30.7707 | 3.7407 | 5.0442 | 2.3135 | 0.539164 |
| 3 | 15.6116 | 7.19304 | 14.6885 | 0.5 | 11.1166 | 3.3623 | 0.504844 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.9688 | 0.3 | 1.883 / 40.8 | element 1 |
| 2 | 5.5501 | 3.0835 | air |  |
| 3 | 14.2926 | 0.3 | 1.8047 / 41 | element 2, asphere |
| 4 | 4.9895 | 0.713 | air | asphere |
| 5 | 6.7134 | 1.2139 | 2.102 / 16.8 | element 3, asphere |
| 6 | 10.3648 | d6 | air | asphere |
| 7 | infinity | -0.2 | air | stop |
| 8 | 3.4918 | 2.2864 | 1.59282 / 68.6 | element 4 |
| 9 | -31.7307 | 0.3 | 1.92286 / 20.9 | element 5 |
| 10 | 12.5586 | 0.6349 | air |  |
| 11 | 3.6622 | 1.3852 | 1.52996 / 55.8 | element 6, asphere |
| 12 | 5.7424 | d12 | air | asphere |
| 13 | 155.4956 | 0.6 | 1.52996 / 55.8 | element 7, asphere |
| 14 | 9.2192 | d14 | air | asphere |
| 15 | 14.2904 | 1.4981 | 1.52996 / 55.8 | element 8, asphere |
| 16 | -102.1173 | 0.31 | air | asphere |
| 17 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -5.91053E-03 | 4.63798E-04 | -1.7494E-05 | 2.80931E-07 | -1.12497E-09 | 0 | 0 |
| 4 | 0 | -6.3544E-03 | 4.88135E-04 | -1.43335E-05 | 2.88384E-08 | 0 | 0 | 0 |
| 5 | 0 | -9.12399E-04 | 1.35279E-04 | -9.31433E-06 | 3.43006E-07 | -2.7018E-08 | 1.45751E-09 | -2.37096E-11 |
| 6 | 0 | -1.202E-03 | 1.87008E-04 | -1.66621E-05 | 4.91911E-07 | -1.88264E-09 | 0 | 0 |
| 11 | 0 | -2.66376E-03 | -1.25721E-03 | 1.04137E-04 | -6.08179E-05 | 9.47513E-07 | 0 | 0 |
| 12 | 0 | 8.50004E-03 | -4.77807E-04 | -1.92535E-04 | -6.07938E-07 | -7.59309E-20 | 0 | 0 |
| 13 | 0 | -1.18707E-02 | 1.92585E-03 | -1.29997E-04 | 3.70505E-06 | 3.4251E-17 | 0 | 0 |
| 14 | 0 | -1.36776E-02 | 1.99858E-03 | -1.25367E-04 | 3.31774E-06 | -3.97699E-17 | 0 | 0 |
| 15 | 0 | -3.50205E-03 | 2.12501E-04 | 2.63673E-06 | -2.15279E-07 | 0 | 0 | 0 |
| 16 | 0 | -1.48131E-03 | -1.18044E-04 | 2.00534E-05 | -5.58704E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.342 | mm | 0.0134 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.48794 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 67.8414 deg, position 1 | 3.52 | mm | 0.0704 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 7.2113 | mm | 0.0288 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5389 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.7707 deg, position 2 | 3.8 | mm | 0.076 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 15.6116 | mm | 0.0624 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50413 | mm | 0.00781 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.6885 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.68402): compared at half of the printed wide half angle;
  the printed 67.8414 deg is the half field.
- **Doubtful value** `ih_2` (calculated 3.92478): the printed height may be that of the image
  sensor, or a rounded field angle.
