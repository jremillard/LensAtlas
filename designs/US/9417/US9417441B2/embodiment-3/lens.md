# Zoom lens, 12 elements, 15.651 to 32.398 mm, f/2.05 to 2.7

- lens: US9417441B2/embodiment-3
- source: US9417441B2
- example: Embodiment 3, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.651 to 32.398
- f_number: 2.05 to 2.7
- half_field_deg: 27.25 to 13.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Projection
optical system and projection apparatus". It has 12 elements and 4 aspheric surfaces. The focal
length is 15.651 to 32.398 mm at f/2.05 to 2.7, with a half field of 27.25 to 13.86 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d9 | d12 | d15 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.6513 | 2.05066 | 27.2453 | 22.8988 | 10.5758 | 8.1819 | 10.6518 | 1.3221 | 12.30565 |
| 2 | 21.0048 | 2.25454 | 20.8141 | 10.3141 | 13.674 | 12.1488 | 6.5828 | 10.9106 | 12.308104 |
| 3 | 32.3975 | 2.70347 | 13.8598 | 0.7991 | 2.6 | 18.0892 | 3.3801 | 28.762 | 12.315225 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.8591 | 1.2 | 1.54814 / 45.8 | element 1 |
| 2 | 18.387 | 1.0156 | air |  |
| 3 | 12.3801 | 2.6 | 1.52996 / 55.8 | element 2, asphere |
| 4 | 9.5638 | 9.3316 | air | asphere |
| 5 | -38.7153 | 1 | 1.48749 / 70.4 | element 3 |
| 6 | 34.4318 | 4.5541 | 1.834 / 37.3 | element 4 |
| 7 | -184.3683 | d7 | air |  |
| 8 | 77.5429 | 3.3702 | 1.48749 / 70.4 | element 5 |
| 9 | -66.1055 | d9 | air |  |
| 10 | 34.8976 | 3.8 | 1.72916 / 54.7 | element 6 |
| 11 | -62.4188 | 0.8329 | 1.64769 / 33.8 | element 7 |
| 12 | 414.7079 | d12 | air |  |
| 13 | infinity | 2.0573 | air | stop |
| 14 | -42.017 | 0.7 | 1.65412 / 39.7 | element 8 |
| 15 | 69.8066 | d15 | air |  |
| 16 | -22.6244 | 0.7 | 1.72047 / 34.7 | element 9 |
| 17 | 48.3121 | 4.017 | 1.53775 / 74.7 | element 10 |
| 18 | -23.1695 | 0.1504 | air |  |
| 19 | 100.8835 | 6.2865 | 1.4965 / 81.5 | element 11, asphere |
| 20 | -26.659 | d20 | air | asphere |
| 21 | 35.914 | 4 | 1.6779 / 50.7 | element 12 |
| 22 | -262.54 | 0.7388 | air |  |
| 23 | infinity | 15.8 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.65 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.26715 | -9.64917E-05 | -7.52921E-07 | 2.05883E-08 | -4.28244E-10 | 5.59767E-12 | -4.55465E-14 | 2.1918E-16 |
| 4 | -0.793009 | -9.79704E-05 | -9.56834E-07 | 3.69768E-08 | -9.52954E-10 | 1.5704E-11 | -1.60416E-13 | 9.78728E-16 |
| 19 | 0 | -1.48796E-05 | -1.35579E-07 | 8.94213E-10 | -6.7859E-12 | 0 | 0 | 0 |
| 20 | 0 | -2.25053E-06 | -1.37128E-07 | 9.18122E-10 | 5.4405E-12 | -3.65609E-13 | 4.77836E-15 | -2.94592E-17 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -5.66296E-19 | 5.89337E-22 |
| 4 | -3.26243E-18 | 4.56484E-21 |
| 19 | 0 | 0 |
| 20 | 7.18888E-20 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.6513 | mm | 0.0626 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.30559 | mm | 0.0492 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 27.2453 deg, position 1 | 7.9 | mm | 0.158 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 21.0048 | mm | 0.084 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.308 | mm | 0.0492 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 32.3975 | mm | 0.13 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.31503 | mm | 0.0493 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
