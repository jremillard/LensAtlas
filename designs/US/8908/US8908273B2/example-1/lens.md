# Zoom lens, 18 elements, 16.48 to 33.95 mm, f/2.88

- lens: US8908273B2/example-1
- source: US8908273B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 33.95
- f_number: 2.88
- half_field_deg: 54 to 31.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Imaging lens, optical apparatus equipped therewith
and method for manufacturing imaging lens". It has 18 elements and 5 aspheric surfaces. The focal
length is 16.48 to 33.95 mm at f/2.88, with a half field of 54 to 31.5 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d22 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.884 | 54 | 27.04 | 3.17 | 12.5 | 38.476183 |
| 2 | 24 | 2.884 | 42 | 11.16 | 7.34 | 5.84 | 48.492294 |
| 3 | 33.95 | 2.884 | 31.5 | 1.8 | 10.71 | 0.23 | 63.23835 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.7 | 3 | 1.7669 / 46.85 | element 1, asphere |
| 2 | 14.895 | 12.67 | air | asphere |
| 3 | -116.242 | 1.55 | 1.883 / 40.76 | element 2 |
| 4 | 156.108 | 2.36 | air |  |
| 5 | -98.828 | 1.5 | 1.60172 / 53.82 | element 3 |
| 6 | 74.978 | 0.2 | 1.55389 / 38.09 | element 4 |
| 7 | 69.232 | 1 | air | asphere |
| 8 | 61.822 | 5.25 | 1.70021 / 28.28 | element 5 |
| 9 | -86.463 | d9 | air |  |
| 10 | 52.267 | 1.05 | 1.84666 / 23.78 | element 6 |
| 11 | 25.362 | 5.29 | 1.61469 / 43.67 | element 7 |
| 12 | -106.021 | 5.34 | air |  |
| 13 | 45.989 | 4.66 | 1.54698 / 54.26 | element 8 |
| 14 | -95.889 | d14 | air |  |
| 15 | infinity | 1.54 | air | stop |
| 16 | -134.732 | 2.16 | 1.83241 / 24.09 | element 9 |
| 17 | -42.936 | 1 | 1.87807 / 37.28 | element 10 |
| 18 | 46.466 | 4.55 | air | asphere |
| 19 | -27.688 | 0.8 | 1.883 / 40.76 | element 11 |
| 20 | -86.93 | 0.15 | air |  |
| 21 | 138.182 | 4.21 | 1.84666 / 23.78 | element 12 |
| 22 | -48.202 | d22 | air |  |
| 23 | 33.276 | 8.09 | 1.49782 / 82.51 | element 13 |
| 24 | -34.972 | 1.1 | 1.85364 / 41.5 | element 14 |
| 25 | 1185.909 | 0.05 | air |  |
| 26 | 52.64 | 5.97 | 1.49782 / 82.51 | element 15 |
| 27 | -53.87 | 0.15 | air |  |
| 28 | 47.612 | 1.1 | 1.883 / 40.76 | element 16 |
| 29 | 20.728 | 11.77 | 1.49782 / 82.51 | element 17 |
| 30 | -42.553 | 1.6 | 1.883 / 40.76 | element 18 |
| 31 | -100.578 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.191E-06 | 3.912E-09 | -2.338E-12 | -3.89E-15 | 4.026E-18 |
| 2 | -0.797 | 6.823E-06 | -5.387E-09 | 1.031E-10 | 0 | 0 |
| 7 | -28.993 | 1.022E-05 | -3.084E-08 | 3.47E-11 | 0 | 0 |
| 18 | 3.319 | -3.261E-06 | 8.254E-10 | -5.135E-11 | 1.568E-13 | 0 |
| 31 | 6.218 | 1.031E-05 | 8.099E-09 | -7.692E-12 | 1.022E-13 | 4.038E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.48 | mm | 0.154 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 54.0 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.5 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 33.95 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 63.23 | mm | 0.253 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
