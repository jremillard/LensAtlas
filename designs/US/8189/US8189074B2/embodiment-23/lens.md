# Zoom lens, 10 elements, 14.302 to 43.947 mm, f/3.6 to 5.75

- lens: US8189074B2/embodiment-23
- source: US8189074B2
- example: Embodiment 23, TABLE-US-00090 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.302 to 43.947
- f_number: 3.6 to 5.75
- half_field_deg: 39.87 to 13.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 10 elements and 3 aspheric surfaces. The focal length is 14.302
to 43.947 mm at f/3.6 to 5.75, with a half field of 39.87 to 13.94 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d12 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.3017 | 3.60063 | 39.8681 | 31.7378 | 3.7589 | 2.8 | 10.6603 | 14.948832 |
| 2 | 24.8417 | 4.70064 | 23.9577 | 11.6595 | 4.8874 | 5.2843 | 6.3685 | 23.591471 |
| 3 | 43.9469 | 5.75092 | 13.9367 | 1.5 | 3.3845 | 8.9492 | 2.6942 | 36.37876 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.5505 | 1.4 | 1.8042 / 46.5 | element 1 |
| 2 | 22.6883 | 4.9731 | air |  |
| 3 | -219.343 | 1 | 1.8042 / 46.5 | element 2 |
| 4 | 18.4932 | 0.3543 | air |  |
| 5 | 19.0578 | 3.7846 | 1.84666 / 23.8 | element 3 |
| 6 | 68.0334 | d6 | air |  |
| 7 | 117.8794 | 1.5395 | 1.68966 / 53 | element 4, asphere |
| 8 | -54.5277 | d8 | air | asphere |
| 9 | 13.4812 | 1 | 1.92286 / 20.9 | element 5 |
| 10 | 9.285 | 2.2194 | 1.72916 / 54.7 | element 6 |
| 11 | 49.0793 | 1.1971 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -99.2744 | 0.7 | 1.71736 / 29.5 | element 7 |
| 14 | 8.785 | 1.7545 | 1.84666 / 23.8 | element 8 |
| 15 | 22.2576 | d15 | air |  |
| 16 | 51.332 | 2.3115 | 1.60602 / 57.4 | element 9 |
| 17 | -28.7851 | 1.9294 | air | asphere |
| 18 | -11.1153 | 1 | 1.48749 / 70.4 | element 10 |
| 19 | -14.6771 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.48389E-04 | 1.86271E-06 | 7.47459E-09 | 4.54402E-10 |
| 8 | 0 | 1.47193E-04 | 2.02307E-06 | 3.8249E-09 | 6.95792E-10 |
| 17 | 0 | 3.95339E-05 | 5.52587E-07 | -5.12231E-09 | 4.48625E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.3017 | mm | 0.0572 | printed | TABLE-US-00090 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.9486 | mm | 0.0598 | printed | TABLE-US-00090 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.8681 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00090 or the text next to it |
| f_2 | focal length | position 2 | 24.8417 | mm | 0.0994 | printed | TABLE-US-00090 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 23.59111 | mm | 0.0944 | printed | TABLE-US-00090 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.9577 deg, position 2 | 11 | mm | 0.22 | printed | TABLE-US-00090 or the text next to it |
| f_3 | focal length | position 3 | 43.9469 | mm | 0.176 | printed | TABLE-US-00090 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 36.37799 | mm | 0.146 | printed | TABLE-US-00090 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.9367 deg, position 3 | 11 | mm | 0.22 | printed | TABLE-US-00090 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
