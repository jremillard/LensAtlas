# Zoom lens, 15 elements, 14.401 to 43.416 mm, f/3.62 to 5.66

- lens: US8004585B2/embodiment-5
- source: US8004585B2
- example: Embodiment 5, TABLE-US-00018 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.401 to 43.416
- f_number: 3.62 to 5.66
- half_field_deg: 40.45 to 14.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and one aspheric surface. The focal length is
14.401 to 43.416 mm at f/3.62 to 5.66, with a half field of 40.45 to 14.17 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 14.401 | 3.62104 | 40.4482 | 0.6229 | 3.4652 | 12.2873 | 15.067146 |
| 2 | 25.0043 | 5.03037 | 24.5894 | 4.6469 | 3.1732 | 4.9179 | 26.511874 |
| 3 | 43.4164 | 5.66149 | 14.1746 | 20.7822 | 4.6556 | 1.6 | 32.518577 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.9607 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 25.9206 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 25.9206 | 6.5509 | 1.8042 / 46.5 | element 3 |
| 4 | 169.0197 | d4 | air |  |
| 5 | 48.5182 | 0.7 | 1.90366 / 31.3 | element 4 |
| 6 | 9.2963 | 4.9156 | air |  |
| 7 | -35.6821 | 0.7 | 1.8042 / 46.5 | element 5 |
| 8 | 24.7006 | 0.2941 | air |  |
| 9 | 18.1265 | 3.4927 | 1.92286 / 20.9 | element 6 |
| 10 | -42.043 | d10 | air |  |
| 11 | -24.1275 | 0.7 | 1.8061 / 33.3 | element 7 |
| 12 | -126.4629 | d12 | air |  |
| 13 | -199.2417 | 1.4397 | 1.8042 / 46.5 | element 8 |
| 14 | -41.6783 | 1.1 | air |  |
| 15 | 16.185 | 3.0463 | 1.7859 / 43.9 | element 9 |
| 16 | -15.2092 | 0.01 | 1.56732 / 42.8 | element 10 |
| 17 | -15.2092 | 0.7171 | 1.84666 / 23.8 | element 11 |
| 18 | 190.4483 | 1.1562 | air |  |
| 19 | infinity | 10.8149 | air | stop |
| 20 | 104.9444 | 3.0031 | 1.51443 / 63.3 | element 12, asphere |
| 21 | -8.8827 | 0.01 | 1.56732 / 42.8 | element 13 |
| 22 | -8.8827 | 0.7 | 1.8042 / 46.5 | element 14 |
| 23 | -78.3191 | 3.2051 | air |  |
| 24 | 26.9178 | 2.3895 | 1.54814 / 45.8 | element 15 |
| 25 | -500 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 20 | 0 | -6.89162E-05 | -1.16507E-07 | -1.02112E-08 | 3.91677E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.401 | mm | 0.0576 | printed | TABLE-US-00018 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.06783 | mm | 0.0603 | printed | TABLE-US-00018 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.4482 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00018 or the text next to it |
| f_2 | focal length | position 2 | 25.0043 | mm | 0.1 | printed | TABLE-US-00018 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.51298 | mm | 0.106 | printed | TABLE-US-00018 or the text next to it |
| f_3 | focal length | position 3 | 43.4164 | mm | 0.174 | printed | TABLE-US-00018 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 32.51998 | mm | 0.13 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
