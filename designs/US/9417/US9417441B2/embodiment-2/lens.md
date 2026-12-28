# Zoom lens, 12 elements, 16 to 33.6 mm, f/2.05 to 2.75

- lens: US9417441B2/embodiment-2
- source: US9417441B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 33.6
- f_number: 2.05 to 2.75
- half_field_deg: 26.88 to 13.61
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection
optical system and projection apparatus". It has 12 elements and 4 aspheric surfaces. The focal
length is 16 to 33.6 mm at f/2.05 to 2.75, with a half field of 26.88 to 13.61 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d10 | d13 | d14 | d16 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.9999 | 2.05008 | 26.8759 | 24.9619 | 10 | 8.618 | 2.6611 | 10.9479 | 0.5 | 12.300675 |
| 2 | 21.5998 | 2.27405 | 20.4281 | 11.3489 | 13.3417 | 12.3995 | 2.5497 | 6.7581 | 11.2909 | 12.300627 |
| 3 | 33.5997 | 2.74866 | 13.6086 | 0.5055 | 2 | 18.3756 | 2.5 | 3.2837 | 31.0241 | 12.301375 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.5641 | 1.2 | 1.54814 / 45.8 | element 1 |
| 2 | 18.1751 | 0.4 | air |  |
| 3 | 10.9387 | 2 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 8.5939 | 9.6494 | air | asphere |
| 5 | -28.8888 | 1 | 1.48749 / 70.4 | element 3 |
| 6 | -260.1616 | 0.6977 | air |  |
| 7 | 74.3038 | 3.3185 | 1.834 / 37.3 | element 4 |
| 8 | -106.1063 | d8 | air |  |
| 9 | 319.3837 | 3.377 | 1.48749 / 70.4 | element 5 |
| 10 | -44.0394 | d10 | air |  |
| 11 | 31.2636 | 0.6 | 1.80518 / 25.5 | element 6 |
| 12 | 25.0391 | 3.3766 | 1.697 / 48.5 | element 7 |
| 13 | 311.6354 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -34.1801 | 0.7014 | 1.65412 / 39.7 | element 8 |
| 16 | 112.4778 | d16 | air |  |
| 17 | -28.756 | 0.7 | 1.834 / 37.3 | element 9 |
| 18 | 42.9885 | 4.6196 | 1.53775 / 74.7 | element 10 |
| 19 | -16.7308 | 0.15 | air |  |
| 20 | -166.5066 | 4.1363 | 1.4971 / 81.6 | element 11, asphere |
| 21 | -30.3355 | d21 | air | asphere |
| 22 | 27.0912 | 6 | 1.59349 / 67 | element 12 |
| 23 | 531.9952 | 0.9415 | air |  |
| 24 | infinity | 15.8 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.65 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.402719 | -1.4348E-04 | -6.74481E-07 | 1.98236E-08 | -4.10397E-10 | 5.30525E-12 | -4.36793E-14 | 2.16642E-16 |
| 4 | -0.744946 | -1.63073E-04 | -9.29959E-07 | 3.83891E-08 | -9.71057E-10 | 1.55915E-11 | -1.57997E-13 | 9.7251E-16 |
| 20 | 0 | -5.55036E-05 | -3.06006E-07 | 1.01989E-09 | -2.97405E-11 | 0 | 0 | 0 |
| 21 | 0 | -4.33393E-05 | -2.31202E-07 | 3.26642E-10 | -1.58192E-11 | 2.7784E-14 | -2.10121E-16 | 1.81191E-30 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -5.85102E-19 | 6.38112E-22 |
| 4 | -3.313E-18 | 4.78029E-21 |
| 20 | 0 | 0 |
| 21 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.9999 | mm | 0.064 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.30042 | mm | 0.0492 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 26.8759 deg, position 1 | 7.9 | mm | 0.158 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 21.5998 | mm | 0.0864 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.3003 | mm | 0.0492 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 33.5997 | mm | 0.134 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.30088 | mm | 0.0492 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
