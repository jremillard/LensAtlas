# Zoom lens, 12 elements, 4.3 to 23.267 mm, f/1.65 to 3.43

- lens: US10114201B2/example-3
- source: US10114201B2
- example: Practical Example 3, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.3 to 23.267
- f_number: 1.65 to 3.43
- half_field_deg: 31.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, image capturing device". It has 12 elements and 6 aspheric surfaces. The focal length is 4.3
to 23.267 mm at f/1.65 to 3.43, with a half field of 31.69 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.2999 | 1.64794 | 31.68965 | 32.3766 | 2.4074 | 2.5388 | 5.671962 |
| 2 | 10.2626 | 2.36762 | 31.68965 | 9.1534 | 7.6251 | 5.5803 | 5.672214 |
| 3 | 23.2668 | 3.42894 | 31.68965 | 0.3 | 14.9632 | 14.068 | 5.672579 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.4874 | 1.4 | 1.7725 / 49.6 | element 1 |
| 2 | 13.9369 | 4.5601 | air |  |
| 3 | 33.7923 | 0.8 | 1.83481 / 42.7 | element 2 |
| 4 | 15.9554 | 4.7964 | air |  |
| 5 | -57.8071 | 0.85 | 1.48749 / 70.4 | element 3 |
| 6 | 16.6315 | 4.0064 | 1.92286 / 20.9 | element 4 |
| 7 | 93.1813 | 2.7943 | air |  |
| 8 | -20.1646 | 0.75 | 1.83481 / 42.7 | element 5 |
| 9 | -39.3445 | d9 | air |  |
| 10 | 15.3887 | 5 | 1.55352 / 71.4 | element 6, asphere |
| 11 | -50.4481 | 1.7026 | air | asphere |
| 12 | infinity | 0.7823 | air | stop |
| 13 | 39.9639 | 0.6 | 1.83481 / 42.7 | element 7 |
| 14 | 12.5826 | 5.8576 | 1.497 / 81.6 | element 8 |
| 15 | -15.9768 | 0.2 | air |  |
| 16 | 28.2268 | 3.5387 | 1.59282 / 68.6 | element 9 |
| 17 | -17.7335 | 0.5 | 1.8061 / 33.3 | element 10 |
| 18 | -1290.8997 | d18 | air |  |
| 19 | 19.3448 | 1.4104 | 1.684 / 31.3 | element 11, asphere |
| 20 | 6.5077 | d20 | air | asphere |
| 21 | 22.7422 | 3.0272 | 1.81607 / 24.1 | element 12, asphere |
| 22 | -28.4604 | d22 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -4.68506E-05 | -5.30856E-07 | 1.00791E-08 | -1.81092E-10 | 0 |
| 11 | 0 | 6.06698E-05 | -5.064E-07 | 8.66107E-09 | -1.71593E-10 | 0 |
| 19 | 0 | -1.21005E-03 | 3.89149E-05 | -8.79174E-07 | 1.07204E-08 | 0 |
| 20 | 0 | -1.73368E-03 | 4.63773E-05 | -1.41376E-06 | 1.68668E-08 | -3.4934E-19 |
| 21 | 0 | 3.73067E-05 | -1.1715E-06 | 1.02286E-07 | -1.04772E-09 | 0 |
| 22 | 0 | 1.0329E-04 | -2.41103E-06 | 1.38368E-07 | -1.37983E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2999 | mm | 0.0172 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.672 | mm | 0.0227 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 31.68965 deg, position 1 | 4.7 | mm | 0.094 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 10.2626 | mm | 0.0411 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.672 | mm | 0.0227 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 23.2668 | mm | 0.0931 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.672 | mm | 0.0227 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 2.37598). The patent means something else, or the number was misread.
