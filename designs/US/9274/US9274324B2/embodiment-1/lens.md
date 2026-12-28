# Zoom lens, 11 elements, 4.87 to 18.505 mm, f/1.44 to 2.5

- lens: US9274324B2/embodiment-1
- source: US9274324B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.87 to 18.505
- f_number: 1.44 to 2.5
- half_field_deg: 42.71 to 12.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 11 elements and 7 aspheric surfaces. The focal length is
4.87 to 18.505 mm at f/1.44 to 2.5, with a half field of 42.71 to 12.99 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d2 | d8 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8701 | 1.4419 | 42.7088 | 0.5 | 27.7559 | 2.2969 | 1.5 |
| 2 | 9.4812 | 1.83212 | 24.7431 | 8.9454 | 10.3818 | 7.0241 | 2.1043 |
| 3 | 18.5051 | 2.50051 | 12.9869 | 18.2293 | 1.0006 | 15.9677 | 2.3765 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.201 | 3.142 | 1.48749 / 70.4 | element 1 |
| 2 | -228.852 | d2 | air |  |
| 3 | 237.631 | 0.75 | 1.88202 / 37.2 | element 2, asphere |
| 4 | 10.924 | 5.586 | air | asphere |
| 5 | -24.527 | 0.951 | 1.48842 / 81.7 | element 3 |
| 6 | 35.11 | 1.4 | air |  |
| 7 | 33.216 | 2.5 | 2.00272 / 19.3 | element 4 |
| 8 | 930.312 | d8 | air |  |
| 9 | 12.554 | 3.5 | 1.86836 / 41.6 | element 5, asphere |
| 10 | 247.24 | 1.272 | air | asphere |
| 11 | 11.292 | 2.058 | 1.72769 / 53.6 | element 6 |
| 12 | 271.358 | 0.5 | 1.8156 / 22.6 | element 7 |
| 13 | 7.591 | 2.679 | air |  |
| 14 | infinity | 2.221 | air | stop |
| 15 | 351.358 | 1 | 1.66688 / 29.7 | element 8 |
| 16 | 17.59 | 0.75 | air |  |
| 17 | 15.111 | 2.5 | 1.725 / 54 | element 9 |
| 18 | -38.415 | d18 | air | asphere |
| 19 | 11.34 | 3 | 1.69548 / 55.9 | element 10 |
| 20 | 30.138 | d20 | air | asphere |
| 21 | 15.886 | 0.75 | 1.88938 / 37.9 | element 11, asphere |
| 22 | 13.587 | 2.63253 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.60161E-05 | 1.35741E-07 | -1.01182E-09 | 2.89791E-12 |
| 4 | 0 | -5.90365E-05 | -4.14701E-07 | 4.2854E-09 | -7.68639E-11 |
| 9 | 0.0926923 | -1.7014E-05 | 9.77899E-07 | -2.27301E-08 | 6.05659E-10 |
| 10 | 0 | 7.12689E-05 | 1.10909E-06 | -1.92216E-08 | 7.96891E-10 |
| 18 | 0 | 3.55157E-05 | 7.63891E-07 | -3.54067E-08 | 8.48322E-10 |
| 20 | 0 | -1.05553E-04 | 7.26019E-06 | -2.35521E-07 | 3.25007E-09 |
| 21 | 0 | -3.32833E-04 | 1.87418E-05 | -5.98809E-07 | 9.07556E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8701 | mm | 0.0195 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.63253 | mm | 0.0105 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.7088 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.4812 | mm | 0.0379 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.63253 | mm | 0.0105 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.7431 deg, position 2 | 4.27 | mm | 0.0854 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18.5051 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.63253 | mm | 0.0105 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.9869 deg, position 3 | 4.27 | mm | 0.0854 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, distance to the image.
