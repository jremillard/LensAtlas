# Zoom lens, 7 elements, 3.34 to 15.561 mm, f/3.02 to 7.17

- lens: US9274326B2/embodiment-5
- source: US9274326B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.34 to 15.561
- f_number: 3.02 to 7.17
- half_field_deg: 70.2 to 14.31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 7 elements and 8 aspheric surfaces. The focal length is
3.34 to 15.561 mm at f/3.02 to 7.17, with a half field of 70.2 to 14.31 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 3.3398 | 3.01623 | 70.1983 | 11.8558 | 3.7 | 2.6 | 0.519749 |
| 2 | 7.2019 | 4.26483 | 30.4911 | 3.8851 | 7.2529 | 3.3978 | 0.528069 |
| 3 | 15.5612 | 7.17231 | 14.314 | 0.5 | 17.516 | 2.6 | 0.502954 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.3356 | 0.3 | 1.72916 / 54.7 | element 1 |
| 2 | 6.672 | 3.4365 | air |  |
| 3 | 2000 | 0.3 | 1.8047 / 41 | element 2, asphere |
| 4 | 9.1169 | 0.91 | air | asphere |
| 5 | 7.7702 | 1.3374 | 2.102 / 16.8 | element 3, asphere |
| 6 | 11.5464 | d6 | air | asphere |
| 7 | infinity | -0.2 | air | stop |
| 8 | 4.0923 | 2.4532 | 1.59282 / 68.6 | element 4 |
| 9 | -8.679 | 0.4 | 2.00272 / 19.3 | element 5 |
| 10 | -14.1812 | 0.15 | air |  |
| 11 | 3.9441 | 0.6 | 1.6069 / 27 | element 6, asphere |
| 12 | 2.7513 | d12 | air | asphere |
| 13 | -319.3402 | 1.1009 | 1.52996 / 55.8 | element 7, asphere |
| 14 | -14.4735 | d14 | air | asphere |
| 15 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -6.56376E-04 | 1.17944E-04 | -4.41215E-06 | 4.97553E-08 | 0 | 0 | 0 |
| 4 | 0 | -1.68637E-03 | 3.01662E-04 | -1.17333E-05 | 1.54893E-07 | 0 | 0 | 0 |
| 5 | 0 | -1.62689E-03 | 1.96202E-04 | -1.42366E-05 | 5.41392E-07 | -2.55425E-08 | 1.15348E-09 | -1.9044E-11 |
| 6 | 0 | -1.14278E-03 | 1.38776E-04 | -1.35566E-05 | 4.65604E-07 | -4.13472E-09 | 0 | 0 |
| 11 | 0 | -8.66551E-03 | -9.32939E-04 | 8.25287E-06 | -5.43877E-06 | 9.47513E-07 | 0 | 0 |
| 12 | 0 | -7.81908E-03 | -1.34816E-03 | 4.93491E-05 | -5.102E-06 | 0 | 0 | 0 |
| 13 | 0 | 1.93926E-03 | -3.03323E-04 | 1.72439E-05 | -2.97228E-07 | 0 | 0 | 0 |
| 14 | 0 | 2.76253E-03 | -3.67896E-04 | 1.81351E-05 | -2.60658E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3398 | mm | 0.0134 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51963 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 70.1983 deg, position 1 | 3.52 | mm | 0.0704 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 7.2019 | mm | 0.0288 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52782 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.4911 deg, position 2 | 3.8 | mm | 0.076 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 15.5612 | mm | 0.0622 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.50225 | mm | 0.00778 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 14.314 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.67853): compared at half of the printed wide half angle;
  the printed 70.1983 deg is the half field.
- **Doubtful value** `ih_2` (calculated 3.9188): the printed height may be that of the image sensor,
  or a rounded field angle.
