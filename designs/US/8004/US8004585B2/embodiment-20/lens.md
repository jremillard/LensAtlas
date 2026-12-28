# Zoom lens, 19 elements, 12.4 to 58.002 mm, f/3.39 to 5.8

- lens: US8004585B2/embodiment-20
- source: US8004585B2
- example: Embodiment 20, TABLE-US-00078 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.4 to 58.002
- f_number: 3.39 to 5.8
- half_field_deg: 44.33 to 10.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 19 elements and 3 aspheric surfaces. The focal length is 12.4
to 58.002 mm at f/3.39 to 5.8, with a half field of 44.33 to 10.51 degrees. The table gives 3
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
| 1 | 12.4001 | 3.39366 | 44.3286 | 0.3 | 10.8135 | 2.4012 | 3.9461 | 14.933565 |
| 2 | 26.8181 | 4.82419 | 22.2858 | 9.4198 | 4.572 | 2.3411 | 0.3726 | 27.815119 |
| 3 | 58.0015 | 5.80135 | 10.5142 | 24.2385 | 1.1 | 3.2012 | 0.3774 | 37.474993 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.7122 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 42.9551 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 42.9551 | 5.0042 | 1.62299 / 58.1 | element 3 |
| 4 | 369.6299 | 0.1 | air |  |
| 5 | 39.9107 | 4.3427 | 1.72916 / 54.7 | element 4 |
| 6 | 155.5855 | d6 | air |  |
| 7 | 37.0208 | 0.7 | 1.883 / 40.8 | element 5 |
| 8 | 8.8325 | 5.0025 | air |  |
| 9 | -20.4238 | 0.7 | 1.83481 / 42.7 | element 6 |
| 10 | 16.5792 | 0.01 | 1.56732 / 42.8 | element 7 |
| 11 | 16.5792 | 3.7801 | 1.84666 / 23.8 | element 8 |
| 12 | -15.2803 | 0.681 | air |  |
| 13 | -10.2396 | 1 | 1.8047 / 41 | element 9, asphere |
| 14 | -26.5531 | d14 | air |  |
| 15 | 45.4397 | 1.5 | 1.66547 / 55.2 | element 10 |
| 16 | -30.0707 | d16 | air | asphere |
| 17 | infinity | 1.5 | air | stop |
| 18 | 12.9242 | 1.8633 | 1.48749 / 70.4 | element 11 |
| 19 | 346.3733 | 0.01 | 1.56732 / 42.8 | element 12 |
| 20 | 346.3733 | 0.6 | 1.8061 / 33.3 | element 13 |
| 21 | 15.3068 | d21 | air |  |
| 22 | 12.365 | 5.9088 | 1.60602 / 57.4 | element 14, asphere |
| 23 | -35.2967 | 0.1 | air |  |
| 24 | 25.3262 | 1 | 1.84666 / 23.8 | element 15 |
| 25 | 12.4049 | 5.3941 | air |  |
| 26 | 77.103 | 5.5881 | 1.48749 / 70.4 | element 16 |
| 27 | -8.126 | 0.01 | 1.56732 / 42.8 | element 17 |
| 28 | -8.126 | 0.7 | 1.8042 / 46.5 | element 18 |
| 29 | -46.7329 | 0.1 | air |  |
| 30 | 36.8566 | 1.9841 | 1.84666 / 23.8 | element 19 |
| 31 | -341.264 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 7.28351E-05 | 7.45521E-07 | -1.74222E-08 | 3.98208E-10 |
| 16 | 0 | 1.57549E-05 | 8.54823E-07 | -4.95846E-08 | 9.7772E-10 |
| 22 | -4.14123 | 2.08375E-04 | -1.78708E-06 | 1.16736E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.4001 | mm | 0.0496 | printed | TABLE-US-00078 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.93352 | mm | 0.0597 | printed | TABLE-US-00078 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.3286 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00078 or the text next to it |
| f_2 | focal length | position 2 | 26.8181 | mm | 0.107 | printed | TABLE-US-00078 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.81486 | mm | 0.111 | printed | TABLE-US-00078 or the text next to it |
| f_3 | focal length | position 3 | 58.0015 | mm | 0.232 | printed | TABLE-US-00078 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.4743 | mm | 0.15 | printed | TABLE-US-00078 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
