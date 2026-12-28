# Zoom lens, 19 elements, 12.4 to 58.001 mm, f/3.39 to 5.8

- lens: US8004585B2/embodiment-19
- source: US8004585B2
- example: Embodiment 19, TABLE-US-00074 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 58.001
- f_number: 3.39 to 5.8
- half_field_deg: 44.34 to 10.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 19 elements and 3 aspheric surfaces. The focal length is 12.4
to 58.001 mm at f/3.39 to 5.8, with a half field of 44.34 to 10.54 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d21 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.4002 | 3.38665 | 44.3351 | 0.3 | 10.7089 | 2.4246 | 3.8922 | 14.947551 |
| 2 | 26.8121 | 4.60269 | 22.0102 | 11.9797 | 5.0772 | 2.4406 | 0.2 | 25.622269 |
| 3 | 58.0013 | 5.8013 | 10.5448 | 24.2009 | 1.1 | 3.2246 | 0.2 | 37.549158 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.264 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 43.5028 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 43.5028 | 4.9946 | 1.62299 / 58.1 | element 3 |
| 4 | 413.5756 | 0.1 | air |  |
| 5 | 39.7223 | 4.3083 | 1.72916 / 54.7 | element 4 |
| 6 | 147.5805 | d6 | air |  |
| 7 | 38.982 | 0.7 | 1.883 / 40.8 | element 5 |
| 8 | 8.8012 | 4.9446 | air |  |
| 9 | -23.63 | 0.7 | 1.83481 / 42.7 | element 6 |
| 10 | 11.2319 | 0.01 | 1.56732 / 42.8 | element 7 |
| 11 | 11.2319 | 4.4163 | 1.86818 / 26.1 | element 8 |
| 12 | -15.5065 | 0.5594 | air |  |
| 13 | -10.5964 | 1 | 1.8047 / 41 | element 9, asphere |
| 14 | -37.0335 | d14 | air |  |
| 15 | 48.8452 | 1.5 | 1.66547 / 55.2 | element 10 |
| 16 | -28.6424 | d16 | air | asphere |
| 17 | infinity | 1.5 | air | stop |
| 18 | 12.1145 | 3.0102 | 1.48749 / 70.4 | element 11 |
| 19 | 206.8252 | 0.01 | 1.56732 / 42.8 | element 12 |
| 20 | 206.8252 | 0.6 | 1.8061 / 33.3 | element 13 |
| 21 | 13.739 | d21 | air |  |
| 22 | 10.2529 | 3.6469 | 1.60602 / 57.4 | element 14, asphere |
| 23 | -35.7265 | 0.1 | air |  |
| 24 | 35.2188 | 0.9998 | 1.83046 / 28.8 | element 15 |
| 25 | 11.7324 | 5.7056 | air |  |
| 26 | 42.3409 | 6.0388 | 1.48749 / 70.4 | element 16 |
| 27 | -8.1466 | 0.01 | 1.56732 / 42.8 | element 17 |
| 28 | -8.1466 | 0.7 | 1.8042 / 46.5 | element 18 |
| 29 | -51.3247 | 0.1 | air |  |
| 30 | 38.6742 | 2.0617 | 1.84666 / 23.8 | element 19 |
| 31 | -187.3781 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 7.39867E-05 | 6.02754E-07 | -2.24402E-08 | 5.25424E-10 |
| 16 | 0 | 1.84273E-05 | 3.35332E-07 | -2.8843E-08 | 6.9752E-10 |
| 22 | -1.12797 | 2.54429E-05 | -9.39921E-08 | 1.65281E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4002 | mm | 0.0496 | printed | TABLE-US-00074 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.94738 | mm | 0.0598 | printed | TABLE-US-00074 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.3351 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00074 or the text next to it |
| f_2 | focal length | position 2 | 26.8121 | mm | 0.107 | printed | TABLE-US-00074 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.62181 | mm | 0.102 | printed | TABLE-US-00074 or the text next to it |
| f_3 | focal length | position 3 | 58.0013 | mm | 0.232 | printed | TABLE-US-00074 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.54806 | mm | 0.15 | printed | TABLE-US-00074 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
