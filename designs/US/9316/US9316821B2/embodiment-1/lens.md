# Zoom lens, 11 elements, 4.87 to 18.504 mm, f/1.44 to 2.3

- lens: US9316821B2/embodiment-1
- source: US9316821B2
- example: Embodiment 1, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.87 to 18.504
- f_number: 1.44 to 2.3
- half_field_deg: 43.01 to 12.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 11 elements and 7 aspheric surfaces. The focal length is
4.87 to 18.504 mm at f/1.44 to 2.3, with a half field of 43.01 to 12.77 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d2 | d8 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8696 | 1.44202 | 43.0143 | 0.5 | 29.3406 | 3.806 | 1.6159 | 1.932693 |
| 2 | 9.3938 | 1.77795 | 25.0088 | 12.1232 | 10.2534 | 6.9419 | 2.5847 | 1.958515 |
| 3 | 18.5044 | 2.29525 | 12.7683 | 34.9683 | 0.7 | 12.9755 | 3.7048 | 1.922168 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 216.757 | 2.857 | 1.48749 / 70.4 | element 1 |
| 2 | -133.711 | d2 | air |  |
| 3 | 88.171 | 0.75 | 1.77448 / 48.4 | element 2, asphere |
| 4 | 11.073 | 6.173 | air | asphere |
| 5 | -33.65 | 0.5 | 1.51377 / 61.2 | element 3 |
| 6 | 40.249 | 0.15 | air |  |
| 7 | 24.489 | 2.5 | 2.00272 / 19.3 | element 4 |
| 8 | 64.556 | d8 | air |  |
| 9 | 10.525 | 2.795 | 1.88589 / 39.4 | element 5, asphere |
| 10 | 92.211 | 0.15 | air | asphere |
| 11 | 10.605 | 1.859 | 1.7447 / 51.5 | element 6 |
| 12 | 36.567 | 0.5 | 1.83644 / 22 | element 7 |
| 13 | 6.742 | 2.177 | air |  |
| 14 | infinity | 0.953 | air | stop |
| 15 | 144.002 | 1 | 1.74316 / 25.2 | element 8 |
| 16 | 14.924 | 0.75 | air |  |
| 17 | 14.324 | 1.776 | 1.79542 / 46.5 | element 9 |
| 18 | -39.442 | d18 | air | asphere |
| 19 | 12.541 | 3 | 1.80271 / 46 | element 10 |
| 20 | 42.533 | d20 | air | asphere |
| 21 | -40.657 | 0.75 | 1.62804 / 33.3 | element 11, asphere |
| 22 | 182.592 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.17088E-05 | 3.37962E-07 | -2.37415E-09 | 5.49658E-12 |
| 4 | 0 | -3.60222E-05 | -3.52002E-07 | 1.10512E-08 | -1.13987E-10 |
| 9 | -0.032076 | -3.26994E-05 | 5.37156E-07 | -2.13251E-08 | 7.20991E-10 |
| 10 | 0 | 7.55776E-05 | 2.05054E-07 | 6.35669E-09 | 4.11386E-10 |
| 18 | 0 | 2.96162E-05 | 1.74765E-08 | 2.91123E-08 | -5.91345E-10 |
| 20 | 0 | 2.45591E-05 | -1.81779E-06 | 9.00675E-08 | -1.89123E-09 |
| 21 | 0 | -1.78372E-04 | 1.46658E-05 | -6.60227E-07 | 9.18649E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8696 | mm | 0.0195 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.93269 | mm | 0.00773 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.0143 deg, position 1 | 3.86 | mm | 0.0772 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 9.3938 | mm | 0.0376 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.95852 | mm | 0.00783 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.0088 deg, position 2 | 4.27 | mm | 0.0854 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 18.5044 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.92218 | mm | 0.00925 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.7683 deg, position 3 | 4.27 | mm | 0.0854 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
