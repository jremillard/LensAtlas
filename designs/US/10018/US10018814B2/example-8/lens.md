# Zoom lens, 15 elements, 16.48 to 58.2 mm, f/2.88 to 4.6

- lens: US10018814B2/example-8
- source: US10018814B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 58.2
- f_number: 2.88 to 4.6
- half_field_deg: 40.8 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 15 elements and 7 aspheric surfaces. The focal length
is 16.48 to 58.2 mm at f/2.88 to 4.6, with a half field of 40.8 to 13.8 degrees. The table gives 3
positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d20 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.88 | 40.8 | 1 | 20.211 | 3 | 2.763 | 13.038 |
| 2 | 34.52 | 4 | 22.4 | 13.111 | 6.075 | 4 | 7.962 | 26.069 |
| 3 | 58.2 | 4.6 | 13.8 | 25 | 1.169 | 12.524 | 10.565 | 33.683 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.01929 | 1.5 | 1.94594 / 18 | element 1 |
| 2 | 38.70649 | 6.705 | 1.804 / 46.6 | element 2 |
| 3 | 208.84711 | d3 | air |  |
| 4 | 54.86747 | 1 | 1.804 / 46.6 | element 3 |
| 5 | 10.90252 | 9.493 | air |  |
| 6 | -29.74452 | 1 | 1.72903 / 54 | element 4, asphere |
| 7 | 85.46789 | 0.533 | air | asphere |
| 8 | 62.70343 | 2.179 | 1.94594 / 18 | element 5 |
| 9 | -203.90514 | d9 | air |  |
| 10 | 52.30971 | 3.2 | 1.72903 / 54 | element 6, asphere |
| 11 | -35.75411 | 1.8 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 47.59945 | 3.6 | 1.48749 / 70.3 | element 7 |
| 14 | 54 | 1 | 1.78472 / 25.6 | element 8 |
| 15 | 25.22974 | 1.2 | air |  |
| 16 | 51.22589 | 1.186 | 1.72903 / 54 | element 9, asphere |
| 17 | 14.51681 | 6.03 | 1.49782 / 82.6 | element 10 |
| 18 | -19.84549 | d18 | air |  |
| 19 | 35.07568 | 1.811 | 1.49782 / 82.6 | element 11 |
| 20 | 102.41627 | d20 | air |  |
| 21 | 44.70967 | 2.605 | 1.55332 / 71.7 | element 12, asphere |
| 22 | -956.47865 | 1.5 | air | asphere |
| 23 | -53.34248 | 1 | 1.8208 / 42.7 | element 13 |
| 24 | 23.47902 | 4.995 | air | asphere |
| 25 | 35.66383 | 3.53 | 1.59319 / 67.9 | element 14 |
| 26 | -477.30582 | 7.997 | air |  |
| 27 | 69.46909 | 4.2 | 1.48749 / 70.3 | element 15 |
| 28 | -64.23027 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.63019E-05 | 2.0387E-07 | -6.42078E-10 | -2.02412E-11 |
| 7 | 0 | -6.2369E-05 | 3.31714E-07 | -2.89054E-09 | 0 |
| 10 | 0 | -3.57796E-05 | -1.16911E-08 | 2.44047E-10 | -3.29234E-12 |
| 16 | 0 | 3.71472E-05 | 4.0958E-08 | 1.14439E-10 | -6.41586E-14 |
| 21 | 0 | -6.1592E-05 | -4.51551E-07 | 1.01307E-08 | -4.84337E-11 |
| 22 | 0 | -6.60557E-05 | -7.74103E-07 | 2.02734E-08 | -1.2633E-10 |
| 24 | 0 | -8.16006E-06 | 2.18577E-07 | -6.23271E-09 | 4.73302E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.038 | mm | 0.0522 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.8 deg, position 1 | 12.51 | mm | 0.25 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 34.52 | mm | 0.138 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.069 | mm | 0.104 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 58.2 | mm | 0.233 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 33.683 | mm | 0.135 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
