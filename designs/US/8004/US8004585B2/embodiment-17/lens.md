# Zoom lens, 12 elements, 12.37 to 58.2 mm, f/3.57 to 5.79

- lens: US8004585B2/embodiment-17
- source: US8004585B2
- example: Embodiment 17, TABLE-US-00066 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.37 to 58.2
- f_number: 3.57 to 5.79
- half_field_deg: 43.11 to 10.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 12 elements and 4 aspheric surfaces. The focal length is 12.37
to 58.2 mm at f/3.57 to 5.79, with a half field of 43.11 to 10.49 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d13 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.37 | 3.56995 | 43.108 | 0.8 | 17.1604 | 2.2642 | 7.7415 | 14.249049 |
| 2 | 26.8312 | 4.89113 | 21.9037 | 12.4979 | 5.9161 | 6.027 | 1.9449 | 30.0186 |
| 3 | 58.2002 | 5.78961 | 10.4919 | 29.9184 | 1.2471 | 3.8046 | 0.9247 | 42.804471 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.1837 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 47.929 | 4.3114 | 1.62299 / 58.1 | element 2 |
| 3 | 270.7651 | 0.1 | air |  |
| 4 | 55.4698 | 2.96 | 1.8042 / 46.5 | element 3 |
| 5 | 152.0196 | d5 | air |  |
| 6 | 35 | 0.7 | 1.90366 / 31.3 | element 4 |
| 7 | 9.5905 | 6.1068 | air |  |
| 8 | -18.7605 | 1.1 | 1.68966 / 53 | element 5, asphere |
| 9 | 27.2068 | 0.2045 | air |  |
| 10 | 21.958 | 2.1035 | 1.94595 / 18 | element 6 |
| 11 | 518.2829 | d11 | air |  |
| 12 | 57.663 | 1.5588 | 1.66547 / 55.2 | element 7, asphere |
| 13 | -25.8397 | d13 | air | asphere |
| 14 | infinity | 0.8 | air | stop |
| 15 | 12.3208 | 4.5 | 1.48749 / 70.4 | element 8 |
| 16 | 53.3447 | 2.9411 | 1.84666 / 23.8 | element 9 |
| 17 | 14.9093 | d17 | air |  |
| 18 | 19.5117 | 5 | 1.48749 / 70.4 | element 10 |
| 19 | -23.8423 | 0.9684 | air |  |
| 20 | -34.7041 | 1.1 | 1.84666 / 23.8 | element 11, asphere |
| 21 | 23.2197 | 2.1941 | air |  |
| 22 | 27.0865 | 4.4398 | 1.7552 / 27.5 | element 12 |
| 23 | -40.2711 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 8 | 0 | 1.14451E-05 | -9.67896E-08 | -3.12143E-09 | 0 | 0 |
| 12 | 0 | -8.09473E-05 | 2.35817E-06 | -5.50379E-08 | 0 | 0 |
| 13 | 0 | -5.63697E-05 | 2.26951E-06 | -5.35582E-08 | 0 | 0 |
| 20 | 0 | -6.16776E-05 | -5.26771E-07 | -8.63502E-09 | 3.94452E-10 | -3.94169E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.37 | mm | 0.0495 | printed | TABLE-US-00066 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.24935 | mm | 0.057 | printed | TABLE-US-00066 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.108 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00066 or the text next to it |
| f_2 | focal length | position 2 | 26.8312 | mm | 0.107 | printed | TABLE-US-00066 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.01939 | mm | 0.12 | printed | TABLE-US-00066 or the text next to it |
| f_3 | focal length | position 3 | 58.2002 | mm | 0.233 | printed | TABLE-US-00066 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.80595 | mm | 0.171 | printed | TABLE-US-00066 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
